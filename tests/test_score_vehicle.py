import importlib.util
import unittest
from pathlib import Path


SCRIPT = Path(__file__).parents[1] / "scripts" / "score_vehicle.py"
SPEC = importlib.util.spec_from_file_location("score_vehicle", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)


def sample():
    return {
        "vehicle": "Example",
        "vin": "5XXG14J27MG011116",
        "categories": {
            name: {"score": 90, "confidence": 1.0} for name in MODULE.WEIGHTS
        },
        "hard_stops": [],
        "unresolved_caps": [],
    }


class ScoreVehicleTests(unittest.TestCase):
    def test_weights_sum_to_100(self):
        self.assertEqual(sum(MODULE.WEIGHTS.values()), 100)

    def test_clean_high_score(self):
        result = MODULE.calculate(sample())
        self.assertEqual(result["score"], 90.0)
        self.assertEqual(result["verdict"], "Strong buy, subject to PPI")

    def test_unresolved_issue_caps_score(self):
        data = sample()
        data["unresolved_caps"] = ["Accident severity unknown"]
        result = MODULE.calculate(data)
        self.assertEqual(result["score"], 69.0)
        self.assertIn("reserve", result["verdict"].lower())

    def test_hard_stop_forces_walk(self):
        data = sample()
        data["hard_stops"] = ["VIN mismatch"]
        self.assertEqual(MODULE.calculate(data)["verdict"], "Walk")

    def test_invalid_vin_rejected(self):
        data = sample()
        data["vin"] = "BADVIN"
        self.assertTrue(MODULE.validate(data))


if __name__ == "__main__":
    unittest.main()
