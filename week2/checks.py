import os
import shutil

MB = 1024 ** 2


def file_sizes(path):
    """Return (size, filepath) for every readable file in a folder."""
    files = []
    for root, dirs, names in os.walk(path):
        for name in names:
            filepath = os.path.join(root, name)
            try:
                files.append((os.path.getsize(filepath), filepath))
            except OSError:
                pass
    return files


class Check:
    """Base class. Every check has a name and a run() method."""
    name = "check"

    def __init__(self, path):
        self.path = path

    def result(self, status, detail):
        return {"name": f"{self.name} ({self.path})", "status": status, "detail": detail}

    def run(self):
        if not os.path.isdir(self.path):
            return self.result("FAIL", "folder does not exist")
        return self.check()

    def check(self):
        raise NotImplementedError


class DiskSpaceCheck(Check):
    name = "Disk space"

    def __init__(self, path, min_free_percent):
        super().__init__(path)
        self.minimum = min_free_percent

    def check(self):
        usage = shutil.disk_usage(self.path)
        free = usage.free / usage.total * 100
        if free < self.minimum:
            status = "FAIL"
        elif free < self.minimum + 10:
            status = "WARN"
        else:
            status = "OK"
        return self.result(status, f"{free:.1f}% free (minimum {self.minimum}%)")


class FolderSizeCheck(Check):
    name = "Folder size"

    def __init__(self, path, max_mb):
        super().__init__(path)
        self.maximum = max_mb

    def check(self):
        size = sum(s for s, _ in file_sizes(self.path)) / MB
        if size > self.maximum:
            status = "FAIL"
        elif size > self.maximum * 0.8:
            status = "WARN"
        else:
            status = "OK"
        return self.result(status, f"{size:.1f} MB (limit {self.maximum} MB)")


class LargeFileCheck(Check):
    name = "Large files"

    def __init__(self, path, max_mb):
        super().__init__(path)
        self.maximum = max_mb

    def check(self):
        big = [p for s, p in file_sizes(self.path) if s / MB > self.maximum]
        status = "WARN" if big else "OK"
        return self.result(status, f"{len(big)} file(s) over {self.maximum} MB")
