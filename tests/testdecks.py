from pathlib import Path
import unittest

from ndc.validate import validate_content


def get_content(filename: Path | str):
    return Path(filename).read_text()


class DeckTests(unittest.TestCase):

    def setUp(self):
        self.test_dir = Path(__file__).parent.parent / "test_decks"

    def test_valid(self):
        x = get_content(self.test_dir / "input_simple")
        is_valid, msg = validate_content(x)
        self.assertTrue(is_valid)
        self.assertEqual(msg, "")

    def test_invalid(self):
        x = get_content(__file__)
        is_valid, msg = validate_content(x)
        self.assertFalse(is_valid)
        self.assertNotEqual(msg, "")
