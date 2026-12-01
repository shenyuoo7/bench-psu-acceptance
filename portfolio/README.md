# BB3 DCP405 calibration and protection evidence

This offline evaluator reads three staged BB3 observations for one DCP405 module and channel. It checks output-state/trip consistency across baseline, overcurrent protection trip and recovery. Baseline VOLT? and MEAS? responses each compare against an independent reference entry and a declared voltage tolerance. Decimal thresholds admit equality at the boundary. The report retains the module and DMM calibration record identifiers.

The sample follows the response encoding in the [upstream BB3 SCPI examples](https://www.envox.eu/eez-bench-box-3/bb3-scpi-reference-manual/10-programming-examples/). All distributed values, the DMM identifier and the 10 mV tolerance are synthetic. Test coverage includes an erroneously enabled output after the simulated trip. This tool replays evidence and sends no SCPI commands. Instrument calibration, load-step waveforms and compliance against a hardware specification are outside the demo.

## Replay

```text
python -B portfolio/bb3_acceptance.py portfolio/demo.json
```

## Regression checks

```text
python -B -m unittest discover -s portfolio -v
```

Requires Python 3.10 or newer and its standard library. Run from the repository root. Exit codes are 0 for accepted evidence, 1 for a reported issue, and 2 for invalid or incomplete input.
