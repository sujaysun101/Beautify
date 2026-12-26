import sys, unittest
sys.path.insert(0, "tools")
from no_show_risk import risk_score, risk_band, needs_reminder

class T(unittest.TestCase):
    def test_score_bounds(self):
        self.assertEqual(risk_score(0, 10, 0, 0), 0.0)
        self.assertEqual(risk_score(10, 10, 365, 60), 1.0)
    def test_new_client_default(self):
        self.assertAlmostEqual(risk_score(0, 0, 0, 0), 0.3)
    def test_bands(self):
        self.assertEqual(risk_band(0.7), "high")
        self.assertEqual(risk_band(0.4), "medium")
        self.assertEqual(risk_band(0.1), "low")
        self.assertTrue(needs_reminder(5, 10, 100, 30))
        self.assertFalse(needs_reminder(0, 10, 0, 0))
        with self.assertRaises(ValueError):
            risk_score(3, 2, 0, 0)

if __name__ == "__main__":
    unittest.main()
