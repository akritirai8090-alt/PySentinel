
# STEP 8: Main Program

import argparse
import json
from datetime import datetime

from checks import (
    DiskSpaceCheck,
    FolderSizeCheck,
    LargeFileCheck,
    FileAgeCheck,
    WebsiteCheck,
    show_uptime_report
)

from config import load_config


# STEP 10: Save Run History

def save_history(results):

    history_file = "history.json"

    try:
        with open(history_file, "r") as file:
            history = json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        history = []

    # Create new run record
    run_record = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "results": results
    }

    history.append(run_record)

    # Keep only last 50 runs
    history = history[-50:]

    with open(history_file, "w") as file:
        json.dump(history, file, indent=4)

    print("\nRun history saved successfully!")


# STEP 12: Display History Summary

def show_summary():

    try:
        with open("history.json", "r") as file:
            history = json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        history = []

    total_runs = len(history)
    total_failures = 0

    for run in history:
        for result in run["results"]:

            if result["status"] == "FAIL":
                total_failures += 1

    print("\n========== PySentinel Summary ==========")
    print("Total Runs:", total_runs)
    print("Total Failures:", total_failures)
    print("========================================")


# STEP 13: Command Line Argument

parser = argparse.ArgumentParser(
    description="PySentinel System Monitoring Tool"
)

parser.add_argument(
    "--summary",
    action="store_true",
    help="Display monitoring history summary"
)

args = parser.parse_args()


# STEP 14: Program Execution

if args.summary:

    show_summary()

else:

    # Load configuration
    config = load_config()

    print("Configuration Loaded Successfully!")
    print(config)

    # Create monitoring checks
    checks = []

    # 1. Disk Space Check
    disk_check = DiskSpaceCheck(
        ".",
        config["min_free_percent"]
    )
    checks.append(disk_check)

    # 2. Folder Size, Large File and File Age Checks
    for folder in config["folders_to_watch"]:

        # Folder Size Check
        folder_check = FolderSizeCheck(
            folder,
            config["max_folder_mb"]
        )
        checks.append(folder_check)

        # Large File Check
        large_file_check = LargeFileCheck(
            folder,
            config["max_file_mb"]
        )
        checks.append(large_file_check)

        # File Age Check
        file_age_check = FileAgeCheck(
            folder,
            days=7
        )
        checks.append(file_age_check)

    # Week 3: Website uptime monitoring
    website_check = WebsiteCheck(
        config.get("sites", []),
        timeout=config.get("request_timeout", 5),
        slow_threshold=config.get("slow_threshold", 2.5)
    )
    checks.append(website_check)

    # Run all monitoring checks
    results = []

    for check in checks:
        result = check.run()
        results.append(result)

        # Display individual website results as well as the overall check
        if result.get("websites"):
            for website in result["websites"]:
                print("  ", website["name"], "|", website["status"], "|", website["detail"])

    # Display colored results
    print("\n========== PySentinel Report ==========")

    for result in results:

        status = result["status"]

        if status == "OK":
            color = "\033[92m"

        elif status == "WARN":
            color = "\033[93m"

        else:
            color = "\033[91m"

        reset = "\033[0m"

        print("\nCheck:", result["name"])
        print("Status:", color + status + reset)
        print("Detail:", result["detail"])

    print("\n========== Report Completed ==========")

    # Save monitoring history
    save_history(results)

    # Week 3: Uptime percentages from uptime.csv
    show_uptime_report()
