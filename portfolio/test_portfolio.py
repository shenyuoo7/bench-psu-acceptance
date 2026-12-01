import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class Bb3Tests(unittest.TestCase):
    def run_replay(self, load_output=1, dmm=4.999):
        rows = {
            "module": "SYNTH-01", "channel": 1,
            "dmm_calibration_id": "DEMO-DMM", "acceptance": {"max_abs_error_v": 0.01},
            "stages": [
                {"name": "baseline", "dmm_v": dmm, "replies": {
                    "INST:NSEL?": "1", "VOLT?": "5.000", "MEAS?": "4.998",
                    "OUTP?": "1", "CURR:PROT:TRIP?": "0"}},
                {"name": "trip", "replies": {"INST:NSEL?": "1", "OUTP?": str(load_output),
                                            "CURR:PROT:TRIP?": "1"}},
                {"name": "recovered", "replies": {"INST:NSEL?": "1", "OUTP?": "1",
                                                 "CURR:PROT:TRIP?": "0"}},
            ],
        }
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "bb3.json"
            source.write_text(json.dumps(rows))
            return subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("bb3_acceptance.py")),
                                   str(source)], capture_output=True, text=True)

    def test_tripped_protection_with_output_enabled_fails(self):
        result = self.run_replay()
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(json.loads(result.stdout)["failures"], ["trip_output_enabled"])

    def test_report_uses_dmm_reference_and_allows_clean_trip_and_recovery(self):
        result = self.run_replay(load_output=0)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["setpoint_error_v"], 0.001)

    def test_voltage_tolerance_boundary_uses_decimal(self):
        result = self.run_replay(load_output=0, dmm=4.99)
        self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
