import json
import os
import sys
from datetime import datetime

from checks import DiskSpaceCheck, FolderSizeCheck, LargeFileCheck
from config import load_config

HISTORY_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "history.json")
COLOURS = {"OK": "\033[92m", "WARN": "\033[93m", "FAIL": "\033[91m"}
RESET = "\033[0m"


def build_checks(config):
    checks = []
    for folder in config["folders"]:
        checks.append(DiskSpaceCheck(folder, config["min_free_percent"]))
        checks.append(FolderSizeCheck(folder, config["max_folder_mb"]))
        checks.append(LargeFileCheck(folder, config["max_file_mb"]))
    return checks


def load_history():
    try:
        with open(HISTORY_FILE, encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_run(results):
    history = load_history()
    history.append({"time": datetime.now().isoformat(timespec="seconds"),
                    "results": results})
    with open(HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history[-50:], f, indent=2)


def print_summary():
    failures = {}
    history = load_history()
    for run in history:
        for r in run["results"]:
            if r["status"] == "FAIL":
                failures[r["name"]] = failures.get(r["name"], 0) + 1
    print(f"Runs recorded: {len(history)}")
    if not failures:
        print("No failures.")
    for name, count in failures.items():
        print(f"{name}: failed {count} time(s)")


def main():
    os.system("")  # turns on colours in Windows
    if "--summary" in sys.argv:
        print_summary()
        return
    results = [check.run() for check in build_checks(load_config())]
    for r in results:
        print(f"{COLOURS[r['status']]}[{r['status']}]{RESET} {r['name']}: {r['detail']}")
    save_run(results)


if __name__ == "__main__":
    main()
