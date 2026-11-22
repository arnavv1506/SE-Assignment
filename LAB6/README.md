# Lab 6 — Code and Branch Coverage

A small, project-specific telemetry rules module and pytest suite are included to exercise statement and branch coverage.

## Run

```sh
python -m pip install pytest coverage
coverage run --branch -m pytest
coverage report -m
```

See [bus_metrics.py](bus_metrics.py) and [test_bus_metrics.py](test_bus_metrics.py). Record actual coverage output and any required screenshots in your lab report.
