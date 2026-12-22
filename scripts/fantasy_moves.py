#!/usr/bin/env python3
"""Validate the scene-effect source and render the human-readable case handbook."""
import argparse
import json
from pathlib import Path

CATALOG = "fantasy-moves.json"
GUIDE = "video.md"
INDEX = "fantasy-moves-index.md"
BROWSE_PAGES = {
    "move": ("cases-moves.md", "招式"),
    "scene": ("cases-scenes.md", "场景"),
    "effect": ("cases-effects.md", "纯特效"),
}


def case_kind(row):
    family=row["family"]
    if family.startswith("场景特效｜"):
        return "scene"
    if family.startswith("纯特效｜"):
        return "effect"
    return "move"
BEGIN = "<!-- BEGIN GENERATED FANTASY MOVES -->"
END = "<!-- END GENERATED FANTASY MOVES -->"
TEXT = {"name": "招式名", "family": "类型", "use": "用途", "staging": "第三步参考",
        "writing": "第四步写法", "boundary": "边界"}
LISTS = {"aliases": "别名", "mediumClues": "媒介线索", "processClues": "过程线索",
         "resultClues": "结果线索"}
ORDER = ("name", "family", "aliases", "mediumClues", "processClues", "resultClues",
         "use", "staging", "writing", "boundary")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def one_line(value, label, limit):
    require(isinstance(value, str) and 0 < len(value) <= limit and value == value.strip()
            and value.isprintable() and not any(marker in value for marker in ("<!--", "-->", "https://", "http://")),
            f"{label}: expected public single-line text (max {limit})")
    return value


def published_video(path, with_sections=False):
    original = (path / GUIDE).read_text(encoding="utf-8")
    if not (path / CATALOG).exists():
        require(BEGIN not in original and END not in original, "fantasy move section has no source catalog")
        return (original, 0, []) if with_sections else (original, 0)
    blob = (path / CATALOG).read_bytes()
    require(0 < len(blob) <= 2 * 1024 * 1024, "fantasy moves catalog exceeds byte budget")
    rows = json.loads(blob)
    require(isinstance(rows, list) and len(rows) >= 1, "expected nonempty fantasy moves array")
    sections, search_names = [], set()
    for number, row in enumerate(rows, 1):
        expected_id = f"fx-{number:03d}"
        require(isinstance(row, dict) and set(row) == {"id", *TEXT, *LISTS} and row["id"] == expected_id,
                f"{expected_id}: unexpected fields or unstable ID")
        lines, evidence = [], set()
        for key in ORDER:
            if key in TEXT:
                val = one_line(row[key], f"{expected_id}/{key}", 420)
                label = TEXT[key]
                if key == "name":
                    require(val.casefold() not in search_names, f"{expected_id}: repeated name {val}")
                    search_names.add(val.casefold())
            else:
                items = row[key]
                require(isinstance(items, list) and (0 if key == "aliases" else 1) <= len(items) <= 10,
                        f"{expected_id}/{key}: expected list")
                label = LISTS[key]
                bucket = set()
                for item in items:
                    token = one_line(item, f"{expected_id}/{key}", 32).casefold()
                    require("、" not in token and token not in bucket,
                            f"{expected_id}/{key}: duplicate or unescaped separator {item}")
                    bucket.add(token)
                target = search_names if key == "aliases" else evidence
                require(not target.intersection(bucket), f"{expected_id}/{key}: overlapping aliases or scene cues")
                target.update(bucket)
                val = "、".join(items)
            lines.append(f"{label}：{val}".rstrip())
        sections.append(f"## {expected_id}\n\n" + "\n\n".join(lines))
    require(original.count(BEGIN) == original.count(END) and original.count(BEGIN) <= 1,
            "expect one terminal generated block")
    if BEGIN in original:
        fixed, block = original.split(BEGIN, 1)
        require(not block.split(END, 1)[1].strip(), "generated block must stay at end of handbook")
    else:
        fixed = original
    clean = fixed.rstrip() + "\n"
    return (clean, len(rows), sections) if with_sections else (clean, len(rows))



def move_index(path, count, sections):
    rows = json.loads((path / CATALOG).read_text(encoding="utf-8"))
    by_kind = {key: [] for key in BROWSE_PAGES}
    for row, section in zip(rows, sections):
        by_kind[case_kind(row)].append((row, section))
    assert sum(len(group) for group in by_kind.values()) == count
    head = ["# 招式、场景与纯特效案例", "",
            "三类案例都从同一套数据浏览，不是独立提示词。不用先有招式名，也不限定题材。", "",
            "[编辑源](fantasy-moves.json)", ""]
    products={}
    for kind, (filename,label) in BROWSE_PAGES.items():
        records=by_kind[kind]
        head.extend([f"## {label}｜{len(records)} 条", "",f"[打开{label}正文页]({filename})", ""])
        for row,_ in records:
            head.append(f'- <a id="{row["id"]}"></a>[{row["name"]}]({filename}#{row["id"]})：{row["use"]}')
        head.append("")
        human_sections=[]
        for row,section in records:
            _,body=section.split("\n\n",1)
            _,body=body.split("\n\n",1)  # The display heading already gives the case name.
            human_sections.append(f'<a id="{row["id"]}"></a>\n\n## {row["name"]}\n\n'+body)
        products[filename]=f"# {label}案例｜{len(records)} 条\n\n[返回总目录]({INDEX})\n\n"+\
            "\n\n".join(human_sections)+"\n"
    return {INDEX:"\n".join(head).rstrip()+"\n",**products}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare generated D sections without writing")
    parser.add_argument("--release", type=Path, default=Path(__file__).resolve().parents[1] / "knowledge-runtime")
    args = parser.parse_args()
    try:
        updated, count, sections = published_video(args.release, with_sections=True)
        target = args.release / GUIDE
        if args.check:
            require(target.read_text(encoding="utf-8") == updated, "fantasy move sections are stale; render before publishing")
        elif target.read_text(encoding="utf-8") != updated:
            target.write_text(updated, encoding="utf-8")
        if count:
            for filename,expected in move_index(args.release,count,sections).items():
                target_index=args.release/filename
                if args.check:
                    require(target_index.is_file() and target_index.read_text(encoding="utf-8")==expected,
                            f"{filename}: case index is stale")
                elif not target_index.is_file() or target_index.read_text(encoding="utf-8")!=expected:
                    target_index.write_text(expected,encoding="utf-8")
        print(f"Fantasy moves: {count}; sections {'verified' if args.check else 'rendered'}.")
    except (OSError, ValueError, IndexError) as exc:
        parser.exit(1, f"Fantasy moves refused: {exc}\n")


if __name__ == "__main__":
    main()
