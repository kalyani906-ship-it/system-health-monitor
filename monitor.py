"""System Health Snapshot: disk space, folder size and largest files."""
import os
import shutil
from datetime import datetime

LOG_FILE = "health_log.txt"


def disk_usage(path):
    """Return (total, used, free) disk space in GB."""
    usage = shutil.disk_usage(path)
    gb = 1024 ** 3
    return usage.total / gb, usage.used / gb, usage.free / gb


def file_sizes(path):
    """Return a list of (size, filepath) for every readable file in a folder."""
    files = []
    for root, dirs, names in os.walk(path):
        for name in names:
            filepath = os.path.join(root, name)
            try:
                files.append((os.path.getsize(filepath), filepath))
            except OSError:  # no permission, broken link, etc.
                pass
    return files


def folder_size(path):
    """Return the total size of a folder in bytes."""
    return sum(size for size, filepath in file_sizes(path))


def largest_files(path, n):
    """Return the n biggest files as (size, filepath), largest first."""
    return sorted(file_sizes(path), reverse=True)[:n]


def human_size(num_bytes):
    """Turn a byte count into readable text, e.g. 5242880 -> '5.0 MB'."""
    for unit in ["B", "KB", "MB", "GB"]:
        if num_bytes < 1024:
            return f"{num_bytes:.1f} {unit}"
        num_bytes /= 1024
    return f"{num_bytes:.1f} TB"


def ask_folder():
    """Ask until the user gives a real folder. Enter means current folder."""
    while True:
        folder = input("Folder to scan (press Enter for current): ").strip().strip('"')
        folder = os.path.expanduser(folder or ".")
        if os.path.isdir(folder):
            return os.path.abspath(folder)
        print("Sorry, that folder does not exist. Please try again.")


def main():
    folder = ask_folder()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    total, used, free = disk_usage(folder)
    size = folder_size(folder)
    free_percent = free / total * 100

    print("\n===== SYSTEM HEALTH SNAPSHOT =====")
    print(f"Time   : {now}")
    print(f"Folder : {folder}")
    print(f"\nDisk total : {total:.1f} GB")
    print(f"Disk used  : {used:.1f} GB")
    print(f"Disk free  : {free:.1f} GB ({free_percent:.1f}%)")
    print(f"\nFolder size: {human_size(size)}")
    print("\nTop 5 largest files:")
    for file_size, filepath in largest_files(folder, 10):
        print(f"  {human_size(file_size):>10}  {filepath}")

    # 'a' appends, so old log lines are kept
    with open(LOG_FILE, "a", encoding="utf-8") as log:
        log.write(f"{now} | free disk: {free_percent:.1f}% | "
                  f"folder: {folder} | size: {human_size(size)}\n")
    print(f"\nSummary saved to {LOG_FILE}")


if __name__ == "__main__":
    main()
