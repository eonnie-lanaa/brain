import sys, unittest
from pathlib import Path
REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "bin" / "lib"))
sys.path.insert(0, str(REPO / "hands" / "lib"))
import os, tempfile
import dream  # noqa: E402

class DuplicateKeyTest(unittest.TestCase):
    def test_a_core_answer_that_names_items_twice_is_no_answer(self):
        # A plain json load keeps the last duplicate: the first list of
        # learnings vanished and only the second reached the dream.
        with tempfile.TemporaryDirectory() as tmp:
            oh = Path(tmp, "oh")
            oh.write_text("#!/bin/sh\n"
                          "echo '{\"result\": {\"items\": [{\"id\": \"a\"}],"
                          " \"items\": [{\"id\": \"b\"}]}}'\n")
            oh.chmod(0o755)
            old = os.environ.get("TEENY_OH")
            os.environ["TEENY_OH"] = str(oh)
            try:
                with self.assertRaises(ValueError):
                    dream._oh("memory_items_list", {})
            finally:
                if old is None:
                    del os.environ["TEENY_OH"]
                else:
                    os.environ["TEENY_OH"] = old

if __name__ == "__main__":
    unittest.main()
