
import shutil
# STEP 1: Base Class
class Check:

    def __init__(self, name):
        self.name = name

    def run(self):
        return {
            "name": self.name,
            "status": "OK",
            "detail": "Check completed successfully"
        }

# STEP 2: Disk Space Check Class
class DiskSpaceCheck(Check):

    def __init__(self, path, min_free_percent=20):
        super().__init__("Disk Space Check")
        self.path = path
        self.min_free_percent = min_free_percent

    def run(self):

        total, used, free = shutil.disk_usage(self.path)

        # Calculate free space percentage
        free_percent = (free / total) * 100

        # Decide status
        if free_percent >= self.min_free_percent:
            status = "OK"

        elif free_percent >= 10:
            status = "WARN"

        else:
            status = "FAIL"

        return {
            "name": self.name,
            "status": status,
            "detail": f"Free space: {free_percent:.2f}%"
        }

# STEP 4: Folder Size Check Class
import os
class FolderSizeCheck(Check):

    def __init__(self, path, max_folder_mb=500):
        super().__init__("Folder Size Check")
        self.path = path
        self.max_folder_mb = max_folder_mb

    def run(self):

        total_size = 0

        for root, dirs, files in os.walk(self.path):
            for file in files:
                file_path = os.path.join(root, file)

                try:
                    total_size += os.path.getsize(file_path)
                except OSError:
                    continue

        folder_mb = total_size / (1024 * 1024)

        if folder_mb <= self.max_folder_mb:
            status = "OK"
        else:
            status = "WARN"

        return {
            "name": self.name,
            "status": status,
            "detail": f"Folder size: {folder_mb:.2f} MB"
        }


# STEP 5: Large File Check Class
import os
class LargeFileCheck(Check):

    def __init__(self, path, max_file_mb=100):
        super().__init__("Large File Check")
        self.path = path
        self.max_file_mb = max_file_mb

    def run(self):

        large_files = []

        for root, dirs, files in os.walk(self.path):
            for file in files:

                file_path = os.path.join(root, file)

                try:
                    size = os.path.getsize(file_path)
                    size_mb = size / (1024 * 1024)

                    if size_mb > self.max_file_mb:
                        large_files.append(file_path)

                except OSError:
                    continue

        if large_files:
            status = "WARN"
            detail = f"Found {len(large_files)} large files"
        else:
            status = "OK"
            detail = "No large files found"

        return {
            "name": self.name,
            "status": status,
            "detail": detail
        }

# STEP 17: File Age Check

import time

class FileAgeCheck(Check):

    def __init__(self, path, days=7):
        super().__init__("File Age Check")
        self.path = path
        self.days = days

    def run(self):

        current_time = time.time()
        recent_files = []

        for root, dirs, files in os.walk(self.path):

            for file in files:

                file_path = os.path.join(root, file)

                try:
                    modified_time = os.path.getmtime(file_path)

                    age_days = (
                        current_time - modified_time
                    ) / (24 * 60 * 60)

                    if age_days <= self.days:
                        recent_files.append(file)

                except OSError:
                    continue

        return {
            "name": self.name,
            "status": "OK",
            "detail": f"Recently modified files: {len(recent_files)}"
        }

    