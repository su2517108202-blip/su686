"""Offline validation of editable specialty source (no network, no new live cases)."""
import json
import re
import sys
import tempfile
import unittest
from itertools import zip_longest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from fantasy_moves import CATALOG, GUIDE, load_catalog, move_index, published_video


def record(n):
    # Synthetic fixtures only, not creative knowledge or publishable material.
    return {
        "id": f"fx-{n:03d}",
        "name": f"测试名称{n}",
        "family": "场景特效｜测试类型",
        "aliases": [f"测试别名{n}"],
        "mediumClues": [f"测试媒介{n}"],
        "processClues": [f"测试过程{n}"],
        "resultClues": [f"测试结果{n}"],
        "use": "测" * 400,
        "staging": "测" * 400,
        "writing": "测" * 400,
        "boundary": "测" * 400,
    }


class EditableSpecialtySourceTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.path = Path(self.temp.name)
        (self.path / GUIDE).write_text("# Existing V1 basic guide\n", encoding="utf-8")
        self.addCleanup(self.temp.cleanup)

    def write(self, rows):
        (self.path / CATALOG).write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")

    def test_large_full_catalog_renders_last_record(self):
        rows = [record(i) for i in range(1, 481)]
        self.write(rows)
        self.assertGreater((self.path / CATALOG).stat().st_size, 2 * 1024 * 1024)
        parsed = load_catalog(self.path)
        self.assertEqual(rows, parsed)
        guide, count, sections = published_video(self.path, with_sections=True, rows=parsed)
        self.assertEqual(guide, "# Existing V1 basic guide\n")
        self.assertEqual(count, len(rows))
        self.assertEqual(len(sections), len(rows))
        self.assertIn("## fx-480", sections[-1])
        self.assertIn(rows[-1]["writing"], sections[-1])
        products = move_index(self.path, count, sections, rows=parsed)
        self.assertIn("fx-480", products["fantasy-moves-index.md"])
        self.assertIn(rows[-1]["name"], products["cases-scenes.md"])
        self.assertIn(rows[-1]["writing"], products["cases-scenes.md"])

    def test_tail_id_never_skipped_even_over_2mib(self):
        rows = [record(i) for i in range(1, 481)]
        rows[-1]["id"] = "fx-999"
        self.write(rows)
        with self.assertRaisesRegex(ValueError, "unstable ID"):
            published_video(self.path)

    def test_tail_alias_never_reused(self):
        rows = [record(i) for i in range(1, 481)]
        rows[-1]["aliases"] = rows[0]["aliases"]
        self.write(rows)
        with self.assertRaisesRegex(ValueError, "overlapping aliases"):
            published_video(self.path)

    def test_overlapping_scene_cues(self):
        rows = [record(1)]
        rows[0]["processClues"] = rows[0]["mediumClues"]
        self.write(rows)
        with self.assertRaisesRegex(ValueError, "overlapping aliases or scene cues"):
            published_video(self.path)

    def test_duplicate_json_keys_rejected(self):
        raw = json.dumps([record(1)], ensure_ascii=False).replace('"id":', '"id": "fx-000", "id":', 1)
        (self.path / CATALOG).write_text(raw, encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "duplicate JSON field"):
            published_video(self.path)

    def test_invalid_utf8_rejected(self):
        (self.path / CATALOG).write_bytes(b"[\xff]")
        with self.assertRaises(UnicodeDecodeError):
            published_video(self.path)

    def test_render_cannot_truncate_on_count_mismatch(self):
        rows = [record(1), record(2)]
        self.write(rows)
        _, count, sections = published_video(self.path, with_sections=True)
        with self.assertRaisesRegex(ValueError, "catalog/sections changed"):
            move_index(self.path, count, sections[:-1], rows=rows)

    def test_editable_catalog_matches_published_v2_shards(self):
        runtime = ROOT / "knowledge-runtime"
        manifest = json.loads((runtime / "manifest-v2.json").read_text(encoding="utf-8"))
        shards = sorted(name for name in manifest["files"] if re.fullmatch(r"F-[0-9]{4}\.json", name))
        published = (row for name in shards for row in json.loads((runtime / name).read_bytes())["rows"])
        pairs = zip_longest(load_catalog(runtime), published, fillvalue={})
        for number, (source, record) in enumerate(pairs, 1):
            expected = f"fx-{number:03d}"
            self.assertEqual(source.get("id"), expected, CATALOG)
            self.assertEqual(record.get("id"), expected, "V2")
            self.assertEqual(source.keys(), record.keys(), expected)
            for key in source:
                self.assertEqual(source[key], record[key], f"{expected}/{key}")

    def test_current_repository_full_source_still_unchanged(self):
        runtime = ROOT / "knowledge-runtime"
        expected, count, sections = published_video(runtime, with_sections=True)
        self.assertEqual(expected.encode("utf-8"), (runtime / GUIDE).read_bytes())
        for name, text in move_index(runtime, count, sections).items():
            self.assertEqual(text.encode("utf-8"), (runtime / name).read_bytes())


if __name__ == "__main__":
    unittest.main()
