# System Health Monitor

A command-line tool in Python that checks disk space, folder size and large files. It uses only the standard library.

## Features
- Disk, folder size and large file checks with OK / WARN / FAIL results
- Thresholds set in a JSON file, with no code changes needed
- History of the last 50 runs, with a failure summary

## Project structure
| Folder | Description |
|---|---|
| `disk-report` | Single script that prints a report and keeps a log |
| `health-checks` | Class-based checks with configurable thresholds |

## Quick start
    cd health-checks
    python main.py
    python main.py --summary
