"""Evaluate an offline DCP405 setpoint, OCP trip, and recovery record."""
import argparse
from decimal import Decimal, InvalidOperation
import json
from pathlib import Path
import sys


def decimal(value):
    number = Decimal(str(value))
    if not number.is_finite():
        raise ValueError("voltage and tolerance values must be finite")
    return number


def state(replies, key):
    value = replies[key]
    if value not in ("0", "1"):
        raise ValueError(f"{key} reply must be 0 or 1")
    return value == "1"


def evaluate(record):
    calibration = record["dmm_calibration_id"]
    module = record["module"]
    channel = record["channel"]
    if (not isinstance(calibration, str) or not calibration.strip()
            or not isinstance(module, str) or not module.strip()
            or type(channel) is not int or not 1 <= channel <= 6):
        raise ValueError("module identifier, channel and DMM calibration identifier are required")
    tolerance = decimal(record["acceptance"]["max_abs_error_v"])
    if tolerance < 0:
        raise ValueError("negative voltage tolerance")
    stages = record["stages"]
    if [row["name"] for row in stages] != ["baseline", "trip", "recovered"]:
        raise ValueError("expected baseline, trip and recovered records in order")
    failures = []
    for stage in stages:
        name, replies = stage["name"], stage["replies"]
        if replies["INST:NSEL?"] != str(channel):
            failures.append(f"{name}_wrong_channel")
        output = state(replies, "OUTP?")
        tripped = state(replies, "CURR:PROT:TRIP?")
        if name == "trip":
            if output:
                failures.append("trip_output_enabled")
            if not tripped:
                failures.append("trip_flag_missing")
        elif not output or tripped:
            failures.append(f"{name}_output_or_protection_state")
    baseline = stages[0]
    target = decimal(baseline["replies"]["VOLT?"])
    measured = decimal(baseline["replies"]["MEAS?"])
    reference = decimal(baseline["dmm_v"])
    setpoint_error = abs(target - reference)
    readback_error = abs(measured - reference)
    if setpoint_error > tolerance:
        failures.append("setpoint_outside_tolerance")
    if readback_error > tolerance:
        failures.append("readback_outside_tolerance")
    return {
        "module": module, "channel": channel, "dmm_calibration_id": calibration,
        "setpoint_error_v": float(setpoint_error), "readback_error_v": float(readback_error),
        "max_abs_error_v": float(tolerance), "failures": failures, "passed": not failures,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path)
    args = parser.parse_args()
    try:
        report = evaluate(json.loads(args.record.read_text(encoding="utf-8"), parse_float=Decimal))
    except (OSError, ValueError, KeyError, TypeError, InvalidOperation) as error:
        print(error, file=sys.stderr)
        return 2
    print(json.dumps(report, indent=2))
    return int(not report["passed"])


if __name__ == "__main__":
    raise SystemExit(main())
