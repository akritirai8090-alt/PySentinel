
import argparse
import json
import time
import html
import webbrowser

from pathlib import Path
from datetime import datetime

from alerts import AlertManager

from checks import (
    DiskSpaceCheck,
    FolderSizeCheck,
    LargeFileCheck,
    FileAgeCheck,
    WebsiteCheck,
    show_uptime_report
)

from config import load_config


# WEEK 1-2: SAVE RUN HISTORY

def save_history(results):

    history_file = "history.json"

    try:
        with open(history_file, "r") as file:
            history = json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        history = []

    run_record = {
        "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "results": results
    }

    history.append(run_record)

    history = history[-50:]

    with open(history_file, "w") as file:
        json.dump(history, file, indent=4)

    print("\nRun history saved successfully!")


# WEEK 2: DISPLAY HISTORY SUMMARY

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


# BUILD ALL MONITORING CHECKS

def build_checks(config):

    checks = []

    disk_check = DiskSpaceCheck(
        ".",
        config["min_free_percent"]
    )
    checks.append(disk_check)

    for folder in config["folders_to_watch"]:

        folder_check = FolderSizeCheck(
            folder,
            config["max_folder_mb"]
        )
        checks.append(folder_check)

        large_file_check = LargeFileCheck(
            folder,
            config["max_file_mb"]
        )
        checks.append(large_file_check)

        file_age_check = FileAgeCheck(
            folder,
            days=7
        )
        checks.append(file_age_check)

    # WEEK 3: WEBSITE UPTIME CHECK

    website_check = WebsiteCheck(
        config.get("sites", []),
        timeout=config.get("request_timeout", 5),
        slow_threshold=config.get("slow_threshold", 2.5)
    )

    checks.append(website_check)

    return checks


# WEEK 4: GENERATE HTML STATUS PAGE

def generate_status_page(results):

    checked_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    rows = ""

    for result in results:

        status = result["status"]

        if status == "OK":
            status_class = "ok"

        elif status == "WARN":
            status_class = "warn"

        else:
            status_class = "fail"

        name = html.escape(str(result["name"]))
        detail = html.escape(str(result["detail"]))

        rows += f"""
        <tr>
            <td>{name}</td>
            <td class="{status_class}">{status}</td>
            <td>{detail}</td>
            <td>{checked_at}</td>
        </tr>
        """

    page = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <meta http-equiv="refresh" content="60">
        <title>PySentinel Status</title>

        <style>
            body {{
                font-family: Arial, sans-serif;
                margin: 30px;
                background: #f4f6f9;
            }}

            h1 {{
                color: #243447;
            }}

            table {{
                width: 100%;
                border-collapse: collapse;
                background: white;
            }}

            th, td {{
                padding: 12px;
                border: 1px solid #ddd;
                text-align: left;
            }}

            th {{
                background: #243447;
                color: white;
            }}

            .ok {{
                color: green;
                font-weight: bold;
            }}

            .warn {{
                color: orange;
                font-weight: bold;
            }}

            .fail {{
                color: red;
                font-weight: bold;
            }}
        </style>
    </head>

    <body>

        <h1>PySentinel System Status</h1>

        <p>Last checked: {checked_at}</p>

        <table>
            <tr>
                <th>Check Name</th>
                <th>Status</th>
                <th>Details</th>
                <th>Last Checked</th>
            </tr>

            {rows}

        </table>

    </body>
    </html>
    """

    with open("status.html", "w", encoding="utf-8") as file:
        file.write(page)

    print("\nHTML status page generated successfully!")


# WEEK 4: RUN ONE MONITORING ROUND

def run_monitoring_round(checks, alert_manager):

    results = []

    print("\n========== PySentinel Monitoring Round ==========")
    print("Time:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    for check in checks:

        result = check.run()
        results.append(result)

        # WEEK 4: FAILURE ALERTS

        alert_manager.check_status(result)

        if result.get("websites"):

            for website in result["websites"]:

                print(
                    "  ",
                    website["name"],
                    "|",
                    website["status"],
                    "|",
                    website["detail"]
                )

    print("\n========== PySentinel Report ==========")

    for result in results:

        print(
            "\nCheck:", result["name"],
            "| Status:", result["status"],
            "| Detail:", result["detail"]
        )

    save_history(results)

    # WEEK 3: UPTIME REPORT

    show_uptime_report()

    # WEEK 4: HTML STATUS PAGE

    generate_status_page(results)

    return results


# WEEK 4: CONTINUOUS WATCH MODE

def watch_mode(checks, alert_manager, interval):

    print("\nPySentinel Watch Mode Started!")
    print("Monitoring interval:", interval, "seconds")
    print("Press Ctrl + C to stop monitoring.")

    first_round = True

    try:

        while True:

            results = run_monitoring_round(
                checks,
                alert_manager
            )

            # Open the status page in browser only once.
            # The page refreshes automatically.

            if first_round:

                status_path = Path("status.html").resolve()
                webbrowser.open(status_path.as_uri())

                first_round = False

            print(
                f"\nNext monitoring round in {interval} seconds..."
            )

            time.sleep(interval)

    except KeyboardInterrupt:

        print("\n\nPySentinel monitoring stopped safely.")

    finally:

        print("Watch Mode Exited.")


# MAIN PROGRAM

def main():

    parser = argparse.ArgumentParser(
        description="PySentinel System Monitoring Tool"
    )

    parser.add_argument(
        "--summary",
        action="store_true",
        help="Display monitoring history summary"
    )

    parser.add_argument(
        "mode",
        nargs="?",
        choices=["watch"],
        help="Run continuous monitoring"
    )

    parser.add_argument(
        "--every",
        type=int,
        default=60,
        help="Monitoring interval in seconds"
    )

    args = parser.parse_args()

    if args.summary:

        show_summary()
        return

    if args.every <= 0:

        parser.error("--every must be greater than zero")

    config = load_config()

    print("Configuration Loaded Successfully!")
    print(config)

    checks = build_checks(config)

    alert_manager = AlertManager()

    if args.mode == "watch":

        watch_mode(
            checks,
            alert_manager,
            args.every
        )

    else:

        results = run_monitoring_round(
            checks,
            alert_manager
        )


if __name__ == "__main__":
    main()
