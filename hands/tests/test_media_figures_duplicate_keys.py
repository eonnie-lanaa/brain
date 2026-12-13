import sys, unittest
from pathlib import Path
REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "bin" / "lib"))
sys.path.insert(0, str(REPO / "hands" / "lib"))
from unittest import mock
from teeny_hands.media import figures  # noqa: E402

class FiguresDuplicateKeyTest(unittest.TestCase):
    def test_a_summary_that_names_type_twice_is_a_failed_lookup(self):
        # A plain json load keeps the last duplicate: disambiguation,
        # then standard read as one person's article.
        answer = b'{"type": "disambiguation", "type": "standard", "wikibase_item": "Q1"}'
        with mock.patch.object(figures, "_get", lambda *a, **k: answer):
            got = figures._look_up("Someone")
        self.assertIn("lookup failed", got["why"])


if __name__ == "__main__":
    unittest.main()
