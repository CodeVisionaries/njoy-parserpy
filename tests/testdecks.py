from pathlib import Path
import unittest

from ndc.validate import validate_content


def get_content(filename: Path | str):
    return Path(filename).read_text()


class DeckTests(unittest.TestCase):

    def setUp(self):
        self.test_dir = Path(__file__).parent.parent / "test_decks"
        # 77 is missing for some odd reason
        self.all_decks = {f"input_{x:02d}" for x in range(1,86) if x not in [77]}

    def test_all_valid(self):
        for deck in sorted(self.all_decks):
            x = get_content(self.test_dir / deck)
            is_valid, msg = validate_content(x)
            self.assertTrue(is_valid, f"Deck {deck} is not valid.")
            self.assertEqual(msg, "", f"Deck {deck} has a problem.")

    def test_invalid(self):
        x = get_content(__file__)
        is_valid, msg = validate_content(x)
        self.assertFalse(is_valid)
        self.assertNotEqual(msg, "")
