#!/usr/bin/env python3
"""Validate the scene-effect source and render the human-readable case handbook."""
import argparse
import json
from pathlib import Path

CATALOG = "fantasy-moves.json"
GUIDE = "video.md"
INDEX = "fantasy-moves-index.md"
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
    rows = json.loads((path / CATALOG).read_text(encoding="utf-8"))
    require(isinstance(rows, list) and 1 <= len(rows) <= 999, "expected fantasy moves array (1–999)")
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
    groups = {}
    for row in rows:
        groups.setdefault(row["family"], []).append(
            f'- [{row["name"]}](#{row["id"]})：{row["use"]}')
    scene_count = sum(row["family"].startswith("场景特效｜") for row in rows)
    head = [f"# 招式与场景特效｜{count-scene_count} 招 · {scene_count} 条场景特效", "",
            "点名称可直接读对应镜头的特效画面、冲击拍和余态。按媒介、过程和结果借拍法，"
            "不用先有招式名，也不限定题材。", "",
            "[编辑源](fantasy-moves.json)"]
    for family, entries in groups.items():
        head.extend(["", f"## {family}", "", *entries])
    return "\n".join(head) + "\n\n" + "\n\n".join(sections) + "\n"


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
            index = args.release / INDEX
            expected = move_index(args.release, count, sections)
            if args.check:
                require(index.exists() and index.read_text(encoding="utf-8") == expected, "fantasy move index is stale")
            elif not index.exists() or index.read_text(encoding="utf-8") != expected:
                index.write_text(expected, encoding="utf-8")
        print(f"Fantasy moves: {count}; sections {'verified' if args.check else 'rendered'}.")
    except (OSError, ValueError, IndexError) as exc:
        parser.exit(1, f"Fantasy moves refused: {exc}\n")


if __name__ == "__main__":
    main()
