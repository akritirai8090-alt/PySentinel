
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

    
# WEEK 3: Website Uptime Check
import csv
from datetime import datetime
import requests

class WebsiteCheck(Check):
    """Checks configured websites and records each result in uptime.csv."""

    def __init__(self, sites, timeout=5, slow_threshold=2.5, csv_file="uptime.csv"):
        super().__init__("Website Uptime Check")
        self.sites = sites
        self.timeout = timeout
        self.slow_threshold = slow_threshold
        self.csv_file = csv_file

    def run(self):
        results = []

        for url in self.sites:
            checked_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            status = "FAIL"
            response_time = ""
            reason = ""

            try:
                response = requests.get(url, timeout=self.timeout)
                response_time = round(response.elapsed.total_seconds(), 3)

                if not 200 <= response.status_code < 400:
                    reason = f"HTTP status code {response.status_code}"
                elif response_time > self.slow_threshold:
                    status = "WARN"
                    reason = f"Slow response: {response_time}s"
                else:
                    status = "OK"
                    reason = f"HTTP {response.status_code}"

            except requests.exceptions.Timeout:
                reason = f"Request timed out after {self.timeout} seconds"
            except requests.exceptions.RequestException as error:
                reason = f"Request failed: {error}"
            except Exception as error:
                reason = f"Unexpected error: {error}"

            results.append({
                "name": f"Website: {url}",
                "status": status,
                "detail": reason,
                "url": url,
                "response_time": response_time
            })

            self._save_result(checked_at, url, status, response_time, reason)

        overall_status = "OK"
        if any(item["status"] == "FAIL" for item in results):
            overall_status = "FAIL"
        elif any(item["status"] == "WARN" for item in results):
            overall_status = "WARN"

        return {
            "name": self.name,
            "status": overall_status,
            "detail": f"Checked {len(results)} website(s); details saved in {self.csv_file}",
            "websites": results
        }

    def _save_result(self, checked_at, url, status, response_time, reason):
        file_exists = os.path.exists(self.csv_file)
        with open(self.csv_file, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if not file_exists or os.path.getsize(self.csv_file) == 0:
                writer.writerow(["timestamp", "url", "status", "response_time_seconds", "reason"])
            writer.writerow([checked_at, url, status, response_time, reason])


def show_uptime_report(csv_file="uptime.csv"):
    """Print uptime percentages calculated from recorded CSV rows."""
    records = {}
    try:
        with open(csv_file, "r", newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                url = row.get("url", "")
                if url:
                    records.setdefault(url, []).append(row.get("status", "FAIL"))
    except FileNotFoundError:
        print("No uptime data found yet. Run the monitor first.")
        return

    print("\n========== Website Uptime Report ==========")
    for url, statuses in records.items():
        successful = sum(status in ("OK", "WARN") for status in statuses)
        percentage = (successful / len(statuses)) * 100
        print(f"{url}: {percentage:.2f}% ({successful}/{len(statuses)} successful checks)")
    print("===========================================")
