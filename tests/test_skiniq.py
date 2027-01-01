import unittest

from api.skiniq import validate_assessment


class SkinIqValidatorTests(unittest.TestCase):
    def test_accepts_valid_assessment(self) -> None:
        self.assertEqual(validate_assessment("combination", ["acne", "redness"], 24), [])

    def test_rejects_invalid_fields(self) -> None:
        errs = validate_assessment("unknown", ["sparkles"], 8)
        self.assertEqual(len(errs), 3)


if __name__ == "__main__":
    unittest.main()
