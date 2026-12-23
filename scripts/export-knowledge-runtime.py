#!/usr/bin/env python3
"""Validate or advance the versioned, public-only executable knowledge release."""
import argparse
import collections
import contextlib
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
from fantasy_moves import published_video

BOOKS = {'A': 'screen-adaptation-reference.md', **dict.fromkeys('BCD', 'design-reference-library.md')}
ROUTES = {x + str(i) for x, n in zip('abcd', (4, 5, 6, 5)) for i in range(1, n + 1)}
MODES = dict(zip(('d1', 'd2', 'd3', 'd4', 'd5'), ('镜头写作', '素材参考', '续写', '返修', '平台或交付专项')))
SHA = re.compile(r'[0-9a-f]{40}')
IDENT = r'[a-z0-9-]+'
ROUTE = re.compile(r'^<a id="route-([abcd][0-9]+)"></a>\s*$', re.M)
CATALOG = re.compile(r'^[-*] \*\*(?:适用场景|触发)\*\*[:：]\s*(.*?)\s*→\s*\[([^\]\n]+)\]\(#(' + IDENT + r')\)\s*$', re.M)
ANCHOR = re.compile(r'^<a id="(' + IDENT + r')"></a>\s*$', re.M)
STOP = re.compile(r'^<!-- end:(' + IDENT + r') -->\s*$', re.M)
LABEL = re.compile(r'^\*\*([^\n*]+?)[。．：:]?\*\*\s*([^\n]*)$', re.M)
PLATFORM = re.compile(r'即梦|Seedance|H3|MiniMax|可灵|Kling|Sora|Veo|画境|画镜|LTX|Runway|Pika|Vidu|Wan\d|EasyFrame', re.I)
def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def git(repo, *args):
    return subprocess.check_output(['git', '-C', str(repo), *args], stderr=subprocess.PIPE, text=True).strip()


def book_index(text, letter):
    entries = {}
    starts, ends = collections.defaultdict(list), collections.defaultdict(list)
    for match in ANCHOR.finditer(text):
        starts[match[1]].append(match)
    for match in STOP.finditer(text):
        ends[match[1]].append(match)
    markers = list(ROUTE.finditer(text))
    seen = set()
    for n, marker in enumerate(markers):
        route = marker[1]
        if route[0] != letter.lower():
            continue
        require(route in ROUTES and route not in seen, f'unknown/duplicate route {route}')
        seen.add(route)
        window = text[marker.end():markers[n + 1].start() if n + 1 < len(markers) else None]
        beginning = re.split(r'^<a id=|^## ', window, maxsplit=1, flags=re.M)[0]
        lines = list(CATALOG.finditer(beginning))
        require(lines and len(lines) == len(re.findall(r'^[-*] \*\*(?:适用场景|触发)\*\*', beginning, re.M)), f'malformed or empty route catalog {route}')
        for match in lines:
            slug = match[3]
            require(slug not in entries and len(starts[slug]) == len(ends[slug]) == 1, f'duplicate/missing anchor or terminator: {slug}')
            start, end = starts[slug][0].end(), ends[slug][0].start()
            require(0 <= start < end and not ANCHOR.search(text, start, end), f'incomplete/nested body: {slug}')
            entries[slug] = (route, match[2], match[1], text[start:end].strip())
    require(seen == {r for r in ROUTES if r[0] == letter.lower()}, f'missing routes: {letter}')
    return entries


# Publish only explicit original teaching illustrations, not source excerpts.
EXAMPLE_LABEL = re.compile(r'^(?:原创(?:例|示例|练习|移用|实写|粗稿|对照|示范)(?:与验证)?|反例|错误示例)$')
def teaching_examples(body):
    values = {'example': [], 'counterexample': []}
    for match in LABEL.finditer(body):
        label, value = match[1].strip().rstrip('。．：:'), match[2].strip()
        if not EXAMPLE_LABEL.fullmatch(label) or not value or len(value)>1000 or PRIVATE.search(value) or re.search(r'<[^>]+>|\[[^\]]+\]\(',value):
            continue
        key = 'example' if label.startswith('原创') else 'counterexample'
        if value not in values[key]:
            values[key].append(value)
    return {key: '；'.join(rows) for key, rows in values.items() if rows and len('；'.join(rows)) <= 1400}


def convert(item, slug, book):
    route, title, trigger, body = item
    require(not re.search(r'<[^>]+>|https?://|\[[^\]]+\]\(', title + trigger), f'unsafe catalog text: {slug}')
    lines = body.splitlines()
    require(lines and lines[0] == '### ' + title, f'source title does not match catalog: {slug}')
    for line in lines[1:]:
        require(not line.strip() or LABEL.fullmatch(line) or line == f'[出处与证据边界](#source-{slug})（核查用）',
                f'unstructured or truncated card body: {slug}')
    fields = collections.defaultdict(list)
    for match in LABEL.finditer(body):
        fields[match[1].rstrip('。．：:')].append(match[2].strip())
    def one(labels, required=False):
        values = [value for label in labels for value in fields[label]]
        require(len(values) <= 1 and (not required or (len(values) == 1 and values[0])), f'missing/ambiguous {labels[0]}: {slug}')
        value = values[0] if values else ''
        require(not re.search(r'<[^>]+>|https?://|\[[^\]]+\]\(', value), f'unsafe external content: {slug}')
        return value
    when = one(('适用', '何时选用'), True)
    steps = one(('写法', '做法'), True).split('原创：', 1)[0].strip()
    acceptance = one(('验收',), True)
    boundary = one(('证据边界', '边界', '不适用'))
    require(len(steps) >= 15 and len(acceptance) >= 8, f'lacks substantive steps or acceptance: {slug}')
    record = dict(id=slug, route=route, title=title, when=when, steps=[steps], acceptance=acceptance,
                  boundary=boundary, status='ready', reference=dict(file=book, anchor=slug), **teaching_examples(body))
    if route[0] == 'd':
        record['mode'] = MODES[route]
        if route in ('d3', 'd4', 'd5') or PLATFORM.search(title + when):
            record.update(status='reference-only', activationBoundary='仅在明确请求且实际入口能力已确认时用，不进入普通创作请求。')
    return record


def encode(data, indent):
    return (json.dumps(data, ensure_ascii=False, indent=indent) + '\n').encode()


def snapshot(repo, sha, prefix):
    return {book: git(repo, 'show', f'{sha}:{prefix}/{book}') for book in set(BOOKS.values())}


def checked_manifest(path):
    rows = json.loads(path.read_text())
    require(isinstance(rows, list), 'reviewed manifest must explicitly list every new card')
    out = {}
    for row in rows:
        require(isinstance(row, list) and len(row) == 4 and all(isinstance(v, str) and v.strip() for v in row), 'manifest row must be [route,id,title,trigger]')
        route, slug, title, trigger = row
        require(route in ROUTES and re.fullmatch(IDENT, slug) and slug not in out, f'invalid/repeated reviewed card: {slug}')
        out[slug] = (route, title, trigger)
    return out


def replace_verified(outputs):
    if not outputs:
        return
    original = {path: path.read_bytes() for path in outputs}
    with tempfile.TemporaryDirectory(prefix='.batch-', dir=next(iter(outputs)).parent) as directory:
        work = Path(directory)
        def stage(subdir, entries):
            location = work / subdir
            location.mkdir()
            for path, data in entries.items():
                target = location / path.name
                with target.open('wb') as file:
                    file.write(data)
                    file.flush()
                    os.fsync(file.fileno())
                require(target.read_bytes() == data, f'failed staged verification: {path.name}')
                target.chmod(path.stat().st_mode & 0o777)
        stage('new', outputs)
        stage('previous', original)
        require(all(path.read_bytes() == data for path, data in original.items()), 'corpus changed during validation')
        applied = []
        try:
            # Rename complete files; publish the release marker last.
            for path in outputs:
                os.replace(work / 'new' / path.name, path)
                applied.append(path)
            require(all(path.read_bytes() == data for path, data in outputs.items()), 'installed contents differ from verified staging')
        except BaseException:
            for path in reversed(applied):
                os.replace(work / 'previous' / path.name, path)
            raise


BASELINES = ('source.md', 'assets.md', 'design.md', 'video.md')
ARTIFACTS = tuple(k + '.json' for k in BOOKS) + BASELINES
PRIVATE = re.compile(r'https?://|(?:/Users/|/Volumes/|/home/)|(?:localhost|127\.0\.0\.1)|(?<![\w.+-])[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}|BEGIN (?:RSA |OPENSSH )?PRIVATE KEY|(?:api[_-]?key|password)\s*[:=]', re.I)
BOOK_REPO = Path(__file__).resolve().parent.parent
RELEASE = BOOK_REPO / 'knowledge-runtime'
MAX_BYTES = 2 * 1024 * 1024
MAX_LOCAL_BYTES = 100 * 1024 * 1024
MAX_LEGACY_TOTAL_BYTES = 8 * 1024 * 1024


def describe(payload):
    return {'sha256': hashlib.sha256(payload).hexdigest(), 'bytes': len(payload)}


def validate_payload(payload, filename, local_source=False):
    cap = MAX_LOCAL_BYTES if local_source and filename.endswith(".json") else MAX_BYTES
    require(0 < len(payload) <= cap, f'{filename}: exceeds artifact size bounds')
    text = payload.decode('utf-8')
    require(not PRIVATE.search(text), f'{filename}: includes unpublished/private material or an external URL')
    return text


def catalog_at(repo, sha):
    require(SHA.fullmatch(sha) and git(repo, 'rev-parse', sha+'^{commit}') == sha, 'expected full canonical public book commit')
    texts = snapshot(repo, sha, 'references')
    return {letter: book_index(texts[book], letter) for letter, book in BOOKS.items()}


def baseline_files(path, verify_specialty=True):
    if verify_specialty:
        rendered_video, _ = published_video(path)
        require(rendered_video == (path / "video.md").read_text(encoding="utf-8"),
                "fantasy moves out of sync: run python3 scripts/fantasy_moves.py")
    chunks = {}
    for filename in BASELINES:
        blob = (path / filename).read_bytes()
        text = validate_payload(blob, filename)
        headers = list(re.finditer(r'^## ([a-z][a-z0-9-]*)\s*$', text, re.M))
        ids = [h[1] for h in headers]
        require(ids and ids[0] == 'base' and len(ids) == len(set(ids)), f'{filename}: bad or duplicate method section')
        require(len(ids) == len(re.findall(r'^## ', text, re.M)), f'{filename}: expected stable section IDs')
        for index,h in enumerate(headers):
            require(text[h.end():headers[index+1].start() if index+1<len(headers) else None].strip(),
                    f'{filename}: empty {h[1]}')
        chunks[filename] = blob
    return chunks


def validate_knowledge(payload, filename, sha, canon, global_ids, local_source=False):
    letter = filename[0]
    parsed = json.loads(validate_payload(payload, filename, local_source))
    expected = {'sourceCommit','records'}
    allowed = expected | ({'sceneEffectCards'} if letter == 'D' else set())
    require(expected <= set(parsed) <= allowed and parsed['sourceCommit'] == sha, f'{filename}: foreign source commit')
    if 'sceneEffectCards' in parsed:
        require(isinstance(parsed['sceneEffectCards'], list) and len(parsed['sceneEffectCards'])>=1,
                f'{filename}: invalid scene effect cards')
    rows = parsed['records']
    require(isinstance(rows,list) and len(rows)==len(canon), f'{filename}: duplicate or missing canonical entries')
    fields = set(('id','route','title','when','steps','acceptance','boundary','status','reference'))
    for row in rows:
        slug, route, title = (row[k] for k in ('id','route','title'))
        require(fields <= row.keys() and row.keys() <= fields | {'mode','activationBoundary','acceptanceFromMethod','example','counterexample'},
                f'{filename}: nonportable metadata on {slug}')
        require(slug not in global_ids and slug in canon and canon[slug][:2] == (route,title)
                and row['reference'] == dict(file=BOOKS[letter],anchor=slug),
                f'{filename}: duplicate, retired, private or wrong-route ID {slug}')
        require(all(isinstance(row[k],str) and row[k].strip() for k in ('when','acceptance'))
                and isinstance(row['boundary'],str) and isinstance(row['steps'],list) and row['steps']
                and all(isinstance(step,str) and step.strip() for step in row['steps']),
                f'{filename}: incomplete executable method: {slug}')
        require(row['status'] in ('ready','reference-only'), f'{filename}: bad activation status')
        for key in ('example','counterexample'):
            if key in row:
                require(row[key] == teaching_examples(canon[slug][3]).get(key), f'{filename}: {slug} example is not from the pinned public card')
        if letter == 'D':
            require(row.get('mode') == MODES[route] and (route in ('d1','d2') or row['status']=='reference-only'),
                    f'{filename}: separate workflow is active in routine D: {slug}')
        global_ids.add(slug)
    return rows


def scene_effect_cards(path, local_source=False):
    file = path / 'fantasy-moves.json'
    if not file.is_file():
        return []
    # The handbook validator checks ordering, unique aliases and all fields.
    published_video(path)
    return json.loads(validate_payload(file.read_bytes(),file.name,local_source))


def knowledge_artifact(letter, sha, rows, effects):
    data = {'sourceCommit':sha,'records':rows}
    if letter=='D' and effects:
        data['sceneEffectCards']=effects
    # Keep runtime D compact without changing its parsed content or the schema.
    return (json.dumps(data, ensure_ascii=False, separators=(',', ':')) + '\n').encode() if letter == 'D' else encode(data,1)


def manifest_for(batch, sha, payload, local_source=False):
    require(local_source or all(0<len(blob)<=MAX_BYTES for blob in payload.values()), 'legacy artifact exceeds 2 MiB')
    require(local_source or sum(map(len,payload.values())) <= MAX_LEGACY_TOTAL_BYTES,
            'legacy aggregate exceeds 8 MiB')
    return {'schemaVersion':1,'batch':batch,'sourceCommit':sha,'files':{
        filename:describe(payload[filename]) for filename in ARTIFACTS}}


def check_shards_pointer(path,pointer):
    require(isinstance(pointer,dict) and set(pointer)=={'manifest-v2.json'}, 'invalid shards pointer structure')
    entry=pointer['manifest-v2.json']
    require(isinstance(entry,dict) and set(entry)=={'bytes','sha256'}
            and type(entry['bytes']) is int and 0<entry['bytes']<=128*1024
            and isinstance(entry['sha256'],str) and re.fullmatch(r'[0-9a-f]{64}',entry['sha256']),
            'invalid shards pointer metadata')
    target=path/'manifest-v2.json'
    require(target.stat().st_size==entry['bytes'], 'V2 manifest byte count mismatch')
    require(entry==describe(target.read_bytes()), 'invalid shards pointer or V2 manifest bytes/hash')

def checked_release(args, manifest, canon, verify_baseline=True):
    pointer = manifest.get('shards')
    allowed = {'schemaVersion','batch','sourceCommit','files'} | ({'shards'} if pointer is not None else set())
    require(set(manifest)==allowed and manifest['schemaVersion']==1
            and type(manifest['batch']) is int and manifest['batch']>0 and set(manifest['files'])==set(ARTIFACTS),
            'invalid release manifest')
    if pointer is not None:
        require(not args.local_source and args.check, 'frozen V1 with V2 pointer is check-only; use external local source to advance')
        # The frozen payload's hashes remain authoritative even when the editable FX source
        # has advanced on V2. Verify the exact pointer rather than silently mutating V1.
        check_shards_pointer(args.release,pointer)
    require(args.local_source or sum(row['bytes'] for row in manifest['files'].values())<=MAX_LEGACY_TOTAL_BYTES,
            'legacy aggregate exceeds 8 MiB')
    dataset, ids = {}, set()
    for k in BOOKS:
        filename = k + '.json'
        blob = (args.release / filename).read_bytes()
        require(describe(blob)==manifest['files'][filename], f'{filename}: SHA-256 or byte count differs from manifest')
        dataset[k] = validate_knowledge(blob, filename, manifest['sourceCommit'], canon[k], ids,args.local_source)
    baseline = baseline_files(args.release,verify_specialty=pointer is None)
    if verify_baseline:
        current_effects = json.loads((args.release/'D.json').read_bytes()).get('sceneEffectCards',[])
        require(pointer is not None or current_effects==scene_effect_cards(args.release,args.local_source),
                'D.json scene effects changed: review explicitly before release')
        require(all(describe(blob)==manifest['files'][fn] for fn,blob in baseline.items()),
                'editable baseline changed: review it, then explicitly refresh manifest with --refresh-baseline')
    return dataset, baseline

def correction_hash(value):
    return hashlib.sha256(json.dumps(value,ensure_ascii=False,separators=(',',':'),sort_keys=True).encode()).hexdigest()

def checked_corrections(path):
    if not path:
        return {}
    records=json.loads(path.read_text())
    require(isinstance(records,list),'corrections must list individual reviewed changes')
    result={}
    for row in records:
        require(set(row)=={'id','beforeSha256','afterSha256','evidence'} and re.fullmatch(IDENT,row['id'])
                and row['id'] not in result and all(re.fullmatch(r'[0-9a-f]{64}',row[k]) for k in ('beforeSha256','afterSha256'))
                and isinstance(row['evidence'],str) and len(row['evidence'].strip())>=8,
                'invalid explicit correction review')
        result[row['id']]=row
    return result

def verify_correction(reviews, used, slug, old, new):
    entry=reviews.get(slug)
    require(entry and entry['beforeSha256']==correction_hash(old) and entry['afterSha256']==correction_hash(new),
            f'{slug}: altered previous method needs explicit correction before/after SHA and evidence')
    used.add(slug)

def verify_effect_history(previous, current, reviews, used):
    require(len(current)>=len(previous), 'cannot delete or renumber prior FX IDs')
    for old,new in zip(previous,current):
        require(old['id']==new['id'] and old['name']==new['name'] and old['family']==new['family'],
                'FX ID/name/family meaning cannot change')
        if old!=new:
            verify_correction(reviews,used,old['id'],old,new)


def run(args):
    path, repo = args.release, args.book_repo
    manifest_path = path / 'manifest.json'
    if args.bootstrap:
        require(not args.corrections,'correction reviews require an existing prior release')
        require(not manifest_path.exists() and args.batch and args.source_commit, 'bootstrap needs destination without manifest plus --batch and --source-commit')
        canon = catalog_at(repo,args.source_commit)
        payload = baseline_files(path)
        ids = set()
        for k in BOOKS:
            fn = k+'.json'
            payload[fn] = (path/fn).read_bytes()
            validate_knowledge(payload[fn],fn,args.source_commit,canon[k],ids,args.local_source)
        require(json.loads(payload['D.json']).get('sceneEffectCards',[])==scene_effect_cards(path,args.local_source), 'bootstrap specialty source differs from D')
        manifest = manifest_for(args.batch,args.source_commit,payload,args.local_source)
        return {manifest_path:encode(manifest,2)}, manifest
    manifest = json.loads(manifest_path.read_text())
    pin=manifest['sourceCommit']
    canon = catalog_at(repo,pin)
    rows, baseline = checked_release(args,manifest,canon,verify_baseline=not (args.refresh_baseline or (args.local_source and not (args.check or args.refresh_examples))))
    if args.check:
        require(not args.source_commit or args.source_commit==pin, 'release has different book commit')
        return {}, manifest
    if args.refresh_examples:
        require(not args.local_source, 'local source corrections require a reviewed new batch')
        payload = dict(baseline)
        output, ids = {}, set()
        effects = json.loads((path/'D.json').read_bytes()).get('sceneEffectCards',[])
        for k in BOOKS:
            fn = k+'.json'
            enriched = [{**row, **teaching_examples(canon[k][row['id']][3])} for row in rows[k]]
            blob = knowledge_artifact(k,pin,enriched,effects)
            validate_knowledge(blob,fn,pin,canon[k],ids,args.local_source)
            payload[fn] = blob
            if blob != (path/fn).read_bytes():
                output[path/fn] = blob
        if not output:
            return {},manifest
        mark = manifest_for(manifest['batch'],pin,payload,args.local_source)
        return {**output,manifest_path:encode(mark,2)},mark
    if args.refresh_baseline:
        require(not args.local_source, 'local source changes require a new reviewed batch, not in-place baseline refresh')
        present={k+'.json':(path/(k+'.json')).read_bytes() for k in BOOKS}
        output={}
        effects=scene_effect_cards(path,args.local_source)
        old_effects=json.loads(present['D.json']).get('sceneEffectCards',[])
        verify_effect_history(old_effects,effects,{},set())
        if old_effects!=effects:
            present['D.json']=knowledge_artifact('D',pin,rows['D'],effects)
            validate_knowledge(present['D.json'],'D.json',pin,canon['D'],set(),args.local_source)
            output[path/'D.json']=present['D.json']
        manifest=manifest_for(manifest['batch'],pin,{**baseline,**present},args.local_source)
        return {**output,manifest_path:encode(manifest,2)},manifest
    require(args.source_commit and args.cards and args.batch,'advancing requires --source-commit, --cards and --batch')
    reviewed = checked_manifest(args.cards)
    corrections=checked_corrections(args.corrections)
    used=set()
    if args.source_commit==pin and args.batch==manifest['batch']:
        require(not corrections, 'replayed corrections require explicit new batch')
        require(not args.local_source or checked_release(args,manifest,canon), 'local source differs from pinned batch')
        for slug,entry in reviewed.items():
            letter=entry[0][0].upper()
            require(canon[letter].get(slug,())[:3]==entry and any(r==convert(canon[letter][slug],slug,BOOKS[letter]) for r in rows[letter]),
                    f'replayed review differs from release: {slug}')
        return {},manifest
    require(args.batch==manifest['batch']+1,'non-contiguous batch')
    require(args.local_source or args.source_commit!=pin,'stale book commit')
    git(repo,'merge-base','--is-ancestor',pin,args.source_commit)
    fresh=catalog_at(repo,args.source_commit)
    payload, ids = {}, set()
    effects=scene_effect_cards(path,args.local_source)
    old_effects=json.loads((path/'D.json').read_bytes()).get('sceneEffectCards',[])
    verify_effect_history(old_effects,effects,corrections,used)
    require(reviewed or corrections or old_effects!=effects, 'empty release: no reviewed new cards/corrections or specialty changes')
    require(not args.local_source or all(describe(blob)==manifest['files'][fn] for fn,blob in baseline.items()), 'shared basis must remain unchanged')
    for k,book in BOOKS.items():
        previous,new = canon[k],fresh[k]
        batch={slug:entry for slug,entry in reviewed.items() if entry[0][0].upper()==k}
        require(not previous.keys() & batch.keys() and new.keys()==previous.keys() | batch.keys(),
                f'{k}: canonical additions are not exactly the reviewed new cases')
        for slug,record in previous.items():
            if new[slug]!=record:
                require(new[slug][:2]==record[:2],f'{slug}: existing ID/route/title cannot change meaning')
                verify_correction(corrections,used,slug,record,new[slug])
        for slug,entry in batch.items():
            require(new[slug][:3]==entry,f'{k}: review and pinned text differ: {slug}')
        fn=k+'.json'
        payload[fn]=knowledge_artifact(k,args.source_commit,[convert(new[row['id']],row['id'],book) if row['id'] in used else row for row in rows[k]]+[convert(new[slug],slug,book) for slug in batch],effects)
        validate_knowledge(payload[fn],fn,args.source_commit,new,ids,args.local_source)
    require(used==set(corrections),'unused correction review(s)')
    manifest=manifest_for(args.batch,args.source_commit,{**baseline,**payload},args.local_source)
    return {**{path/k:data for k,data in payload.items()},manifest_path:encode(manifest,2)},manifest


def main():
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--book-repo',type=Path,default=BOOK_REPO)
    cli.add_argument('--release',type=Path,default=RELEASE)
    cli.add_argument('--source-commit')
    cli.add_argument('--batch',type=int)
    cli.add_argument('--cards',type=Path)
    cli.add_argument('--apply',action='store_true')
    cli.add_argument('--local-source',action='store_true',help='allow large local-only raw JSON inputs; never write published knowledge-runtime')
    cli.add_argument('--corrections',type=Path,help='explicit reviewed same-ID correction entries with before/after SHA256 and evidence')
    mode=cli.add_mutually_exclusive_group()
    mode.add_argument('--bootstrap',action='store_true')
    mode.add_argument('--refresh-baseline',action='store_true')
    mode.add_argument('--refresh-examples',action='store_true',help='add only pinned original illustrations to existing cases')
    mode.add_argument('--check',action='store_true')
    args=cli.parse_args()
    try:
        require(not args.local_source or args.release.resolve().name!='knowledge-runtime', 'local source cannot be a public knowledge-runtime directory')
        fd=os.open(args.release,os.O_RDONLY)
        with contextlib.ExitStack() as stack:
            stack.callback(os.close,fd)
            fcntl.flock(fd,fcntl.LOCK_EX if args.apply else fcntl.LOCK_SH)
            changes,manifest=run(args)
            if changes and args.apply:
                # First audited release writes only the new marker; routine advances replace existing files.
                if args.bootstrap:
                    target=args.release/'manifest.json'
                    with tempfile.NamedTemporaryFile(dir=args.release,delete=False) as file:
                        file.write(changes[target])
                        file.flush()
                        os.fsync(file.fileno())
                    os.chmod(file.name,0o644)
                    os.replace(file.name,target)
                else:
                    replace_verified(changes)
            print(json.dumps({'batch':manifest['batch'],'sourceCommit':manifest['sourceCommit'],
                              'files':manifest['files'],'wouldChange':list(p.name for p in changes),
                              'applied':bool(changes and args.apply)},ensure_ascii=False,indent=2))
    except (ValueError,OSError,KeyError,TypeError,subprocess.CalledProcessError) as err:
        print(f'Knowledge release refused: {err}',file=sys.stderr)
        return 1
    return 0


if __name__=='__main__':
    sys.exit(main())
