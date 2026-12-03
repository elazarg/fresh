"""Run small end-to-end regression checks using only the standard library."""

from fractions import Fraction
from itertools import combinations
import json
from pathlib import Path
import subprocess
import sys
import unittest


HERE = Path(__file__).resolve().parent


def command(script, *args, data=None):
    run = subprocess.run(
        [sys.executable, "-B", str(HERE / script), *args],
        input=None if data is None else json.dumps(data),
        text=True,
        capture_output=True,
        check=True,
    )
    return json.loads(run.stdout)


class AuditTests(unittest.TestCase):
    def test_published_asep(self):
        for field, dimension, defect in (("difference", 2, "0"), ("single_site", 0, "2/15")):
            with self.subTest(field=field):
                model = command("asep4.py", field)
                report = command("audit.py", "-", data=model)
                self.assertEqual(report["blind_dimension"], dimension)
                self.assertEqual(len(report["minimum_monitored_edges"]), dimension)
                actual = command("asep4.py", field, "--verify-actual")
                self.assertEqual(actual["actual_asep_current_hidden"], bool(dimension))
                base_two = next(check for check in actual["checks"] if check["base"] == "2")
                self.assertEqual(base_two["maximum_defect"], defect)

    def test_finite_setting_vs_full_sweep(self):
        states = list("abcd")
        stationary = {"a": "2/5", "b": "3/10", "c": "1/5", "d": "1/10"}
        field = {state: index for index, state in enumerate(states)}
        weights = {state: 2 ** index for state, index in field.items()}
        model = {
            "states": states,
            "edges": list(combinations(states, 2)),
            "stationary": stationary,
            "design": [{"weights": weights}],
        }
        report = command("audit.py", "--rates", "-", data=model)
        self.assertEqual(report["blind_dimension"], 1)
        self.assertEqual(len(report["minimum_monitored_edges"]), 1)
        currents = {tuple(item["edge"]): Fraction(item["current"]) for item in report["witness"]}
        self.assertNotEqual(currents.get(tuple(report["minimum_monitored_edges"][0]), 0), 0)
        for rates_name in ("reversible_rates", "witness_rates"):
            for tilt in (dict.fromkeys(states, 1), weights):
                outflow = dict.fromkeys(states, Fraction(0))
                for item in report["rates"]:
                    u, v = item["edge"]
                    q_uv, q_vu = map(Fraction, item[rates_name])
                    self.assertGreater(min(q_uv, q_vu), 0)
                    current = (Fraction(stationary[u]) * tilt[u] ** 2 * q_uv * tilt[v] / tilt[u]
                               - Fraction(stationary[v]) * tilt[v] ** 2 * q_vu * tilt[u] / tilt[v])
                    outflow[u] += current
                    outflow[v] -= current
                    if tilt[u] == tilt[v] == 1:
                        expected = 0 if rates_name == "reversible_rates" else currents.get((u, v), 0)
                        self.assertEqual(current, expected)
                self.assertTrue(all(value == 0 for value in outflow.values()))
        model["design"] = [{"fields": [field]}]
        report = command("audit.py", "-", data=model)
        self.assertEqual(report["blind_dimension"], 0)
        self.assertTrue(report["identifiable"])


if __name__ == "__main__":
    unittest.main()
