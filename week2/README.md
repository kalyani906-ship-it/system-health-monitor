# Week 2: Configurable Checks

Each health check is a class that returns OK, WARN or FAIL. Thresholds are set in `config.json`.

    python main.py             # run all checks
    python main.py --summary   # failure counts from the last 50 runs
