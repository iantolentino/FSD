import unittest

from slugline import slugify


class SlugifyTest(unittest.TestCase):
    def test_accents_and_punctuation(self):
        self.assertEqual(slugify("Crème Brûlée, 2 ways"), "creme-brulee-2-ways")

    def test_trims_and_joins_separators(self):
        self.assertEqual(slugify("  --Hello___World--  "), "hello-world")

    def test_nothing_left(self):
        for title in ("", "!!!", "你好"):
            with self.subTest(title=title), self.assertRaises(ValueError):
                slugify(title)


if __name__ == "__main__":
    unittest.main()
