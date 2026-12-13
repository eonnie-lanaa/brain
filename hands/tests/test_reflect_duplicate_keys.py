import sys, unittest
from pathlib import Path
REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "bin" / "lib"))
sys.path.insert(0, str(REPO / "hands" / "lib"))
import reflect  # noqa: E402

class ReflectDuplicateKeyTest(unittest.TestCase):
    def test_an_answer_that_names_ops_twice_is_no_answer(self):
        # A plain json load keeps the last duplicate: the first list of
        # operations vanished and only the second reached the page.
        with self.assertRaises(reflect.NoJSON):
            reflect._json('{"ops": [], "ops": [{"op": "retire", "id": "m1"}]}')
        with self.assertRaises(reflect.NoJSON):
            reflect._json('{"ops": [], "ops": [{"op": "retire", "id": "m1"}]}', salvage=True)


if __name__ == "__main__":
    unittest.main()
