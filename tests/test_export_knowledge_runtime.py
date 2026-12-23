import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "scripts"))
spec = importlib.util.spec_from_file_location("knowledge_export", ROOT / "scripts/export-knowledge-runtime.py")
export = importlib.util.module_from_spec(spec)
spec.loader.exec_module(export)


class ExportReviewTests(unittest.TestCase):
    def test_review_counts_are_not_quota(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "cards.json"
            rows = [["a1", "a-test", "A", "situation"], ["b2", "b-test", "B", "situation"],
                    ["b2", "b-other", "B2", "situation"]]
            path.write_text(json.dumps(rows), encoding="utf8")
            self.assertEqual(len(export.checked_manifest(path)), 3)
            path.write_text("[]", encoding="utf8")
            self.assertEqual(export.checked_manifest(path), {})
            path.write_text(json.dumps(rows + [rows[0]]), encoding="utf8")
            with self.assertRaisesRegex(ValueError, "repeated"):
                export.checked_manifest(path)

    def test_large_local_source_only(self):
        large = b'"' + b'x' * export.MAX_BYTES + b'"'
        self.assertEqual(export.validate_payload(large, "D.json", True), large.decode())
        with self.assertRaisesRegex(ValueError, "size bounds"):
            export.validate_payload(large, "D.json", False)
        with self.assertRaisesRegex(ValueError, "size bounds"):
            export.validate_payload(large, "video.md", True)
        with self.assertRaisesRegex(ValueError, "private material"):
            export.validate_payload(b'"/Users/private"', "D.json", True)

    def test_frozen_pointer_checks_structure_size_and_hash(self):
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)
            target=path/"manifest-v2.json"
            target.write_bytes(b"x"*(17*1024))
            pointer={target.name:export.describe(target.read_bytes())}
            export.check_shards_pointer(path,pointer)
            for bad in ([], {}, {"other":pointer[target.name]}, {target.name:{"bytes":1,"sha256":"x"}}):
                with self.assertRaises(ValueError):
                    export.check_shards_pointer(path,bad)
            target.write_bytes(b"x"*(128*1024+1))
            with self.assertRaises(ValueError):
                export.check_shards_pointer(path,{target.name:export.describe(target.read_bytes())})
            target.write_bytes(b"x"*(17*1024))
            target.write_bytes(b"y"*(17*1024))
            with self.assertRaisesRegex(ValueError,"hash"):
                export.check_shards_pointer(path,pointer)

    def test_fx_correction_must_be_evidence_pinned_and_same_identity(self):
        old = {"id": "fx-001", "name": "same method", "family": "same family", "writing": "old"}
        new = {**old, "writing": "corrected"}
        with self.assertRaisesRegex(ValueError, "explicit correction"):
            export.verify_effect_history([old], [new], {}, set())
        review = {"fx-001": {"id": "fx-001", "beforeSha256": export.correction_hash(old),
                             "afterSha256": export.correction_hash(new), "evidence": "reviewed evidence"}}
        used = set()
        export.verify_effect_history([old], [new], review, used)
        self.assertEqual(used, {"fx-001"})
        with self.assertRaisesRegex(ValueError, "cannot delete"):
            export.verify_effect_history([old], [], review, set())
        with self.assertRaisesRegex(ValueError, "meaning cannot change"):
            export.verify_effect_history([old], [{**new, "name": "different method"}], review, set())
        with self.assertRaisesRegex(ValueError, "explicit correction"):
            export.verify_effect_history([old], [{**new, "writing": "other content"}], review, set())


if __name__ == "__main__":
    unittest.main()
