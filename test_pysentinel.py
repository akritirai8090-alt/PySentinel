
import csv
from unittest.mock import patch

import requests

from alerts import AlertManager
from checks import DiskSpaceCheck, WebsiteCheck, show_uptime_report


# TEST 1: DISK SPACE THRESHOLD LOGIC

def test_disk_space_threshold():

    fake_disk = (1000, 850, 150)

    with patch("checks.shutil.disk_usage", return_value=fake_disk):
        check = DiskSpaceCheck(".", min_free_percent=20)
        result = check.run()

    assert result["status"] == "WARN"


# TEST 2: ALERT AFTER TWO CONSECUTIVE FAILURES

def test_alert_after_two_failures(tmp_path):

    alert_file = tmp_path / "alerts.log"

    manager = AlertManager(
        alert_file=str(alert_file)
    )

    result = {
        "name": "Test Check",
        "status": "FAIL"
    }

    manager.check_status(result)

    # First failure should not generate an alert
    assert not alert_file.exists()

    manager.check_status(result)

    # Second failure should generate an alert
    assert alert_file.exists()

    content = alert_file.read_text()

    assert "ALERT" in content
    assert "failed 2 consecutive times" in content


# TEST 3: WEBSITE UPTIME REPORT MATHS

def test_uptime_report_calculation(tmp_path, capsys):

    csv_file = tmp_path / "uptime.csv"

    rows = [
        {
            "timestamp": "2026-12-05 10:00:00",
            "url": "https://test.com",
            "status": "OK",
            "response_time_seconds": "0.5",
            "reason": "HTTP 200"
        },
        {
            "timestamp": "2026-12-05 10:01:00",
            "url": "https://test.com",
            "status": "FAIL",
            "response_time_seconds": "0",
            "reason": "Connection failed"
        }
    ]

    with open(csv_file, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=[
                "timestamp",
                "url",
                "status",
                "response_time_seconds",
                "reason"
            ]
        )

        writer.writeheader()
        writer.writerows(rows)

    show_uptime_report(str(csv_file))

    output = capsys.readouterr().out

    assert "50.00%" in output
    assert "1/2 successful checks" in output


# TEST 4: WEBSITE FAILURE USING MOCK

def test_website_failure_mocked(tmp_path):

    with patch(
        "checks.requests.get",
        side_effect=requests.exceptions.ConnectionError(
            "Mock connection failure"
        )
    ) as mock_get:

        check = WebsiteCheck(
            ["https://fake-test.example"],
            timeout=5,
            slow_threshold=2.5,
            csv_file=str(tmp_path / "test_uptime.csv")
        )

        result = check.run()

    assert mock_get.called
    assert result["status"] == "FAIL"
    assert result["websites"][0]["status"] == "FAIL"
