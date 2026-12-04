
# PySentinel – System Health & Website Uptime Monitoring Tool

## About the Project

PySentinel is a Python-based monitoring application designed to monitor local system health and website availability. It combines object-oriented programming, configurable monitoring thresholds, automated error handling, continuous monitoring, alert notifications, and data logging to generate useful monitoring reports.

The project was developed incrementally across four weeks, integrating system monitoring, website uptime tracking, automated alerts, and an HTML status dashboard.

## Features

### Week 1 – System Monitoring

- Monitors total, used, and free disk space.
- Calculates folder size.
- Identifies the top 5 largest files.
- Converts bytes into human-readable units (KB, MB, GB).
- Saves system health reports in `health_log.txt`.

### Week 2 – Object-Oriented Monitoring

- Implements OOP classes for disk space, folder size, large files, and file age checks.
- Loads configurable thresholds from `config.json`.
- Displays colored terminal statuses (OK, WARN, FAIL).
- Stores the last 50 monitoring runs in `history.json`.
- Provides monitoring statistics through the `--summary` command.

### Week 3 – Website Uptime Monitoring

- Checks multiple configured websites using the Python `requests` library.
- Implements request timeouts to prevent indefinite waiting.
- Measures website response times.
- Identifies HTTP errors, slow responses, timeouts, and connection failures.
- Continues monitoring even when a website is unreachable.
- Logs timestamps, URLs, statuses, response times, and failure reasons in `uptime.csv`.
- Calculates uptime percentages using recorded CSV entries.

### Week 4 – Automated Monitoring, Alerts & Testing

- Implements continuous monitoring through Watch Mode.
- Supports configurable monitoring intervals using the `--every` argument.
- Automatically runs system and website monitoring checks at scheduled intervals.
- Generates an HTML status dashboard (`status.html`) displaying the latest monitoring results.
- Automatically refreshes the HTML dashboard every 60 seconds.
- Implements an `AlertManager` to track consecutive monitoring failures.
- Generates an alert after two consecutive failures.
- Logs recovery messages when a failed check becomes operational again.
- Saves alert messages with timestamps in `alerts.log`.
- Handles `Ctrl + C` safely to stop continuous monitoring.
- Includes automated test cases using `pytest`.

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- Requests
- JSON
- CSV
- HTML
- Pytest
- OS and Shutil
- Datetime
- Argparse

## How to Run

### 1. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### 2. Run the Monitoring Application

```bash
python main.py
```

### 3. View Monitoring History Summary

```bash
python main.py --summary
```

### 4. Start Continuous Monitoring

```bash
python main.py watch
```

### 5. Set a Custom Monitoring Interval

```bash
python main.py watch --every 10
```

The interval is specified in seconds. Stop continuous monitoring safely using `Ctrl + C`.

## Configuration

The application uses `config.json` to configure:

- Minimum free disk space percentage.
- Maximum folder size.
- Maximum individual file size.
- Folders to monitor.
- Websites to check.
- Request timeout.
- Slow response threshold.

Website URLs can be modified to monitor different websites or test failure scenarios.

## Testing and Error Handling

PySentinel was tested under different conditions:

- Successful website responses (HTTP 200).
- HTTP 404 error responses.
- Invalid and unreachable website URLs.
- Slow website responses.
- Network disconnection (Wi-Fi OFF).
- Continuous monitoring using Watch Mode.
- Alert generation after two consecutive failures.
- Recovery notification after a failed check becomes operational again.

The application handles website request failures without terminating the complete monitoring process.

### Automated Testing with Pytest

Four automated tests were implemented to verify:

1. Disk space threshold logic.
2. Alert generation after two consecutive failures.
3. Website uptime percentage calculations.
4. Website connection failure handling using mocked requests.

**Test Results:** 4 passed successfully.

Run the tests using:

```bash
python -m pytest -v
```

## HTML Status Dashboard

PySentinel automatically generates an HTML status dashboard named `status.html`.

The dashboard displays:

- Latest monitoring timestamp.
- Individual check names.
- Monitoring statuses (OK, WARN, FAIL).
- Monitoring details.

The dashboard refreshes automatically every 60 seconds.

Open `status.html` in a web browser to view the latest monitoring results.

## Project Files

| File | Description |
|---|---|
| `monitor.py` | Week 1 system monitoring functionality |
| `main.py` | Main application integrating all monitoring features |
| `checks.py` | OOP system checks and WebsiteCheck |
| `config.py` | JSON configuration loader |
| `config.json` | Monitoring thresholds and website settings |
| `alerts.py` | Consecutive failure alerts and recovery notifications |
| `test_pysentinel.py` | Automated pytest test cases |
| `requirements.txt` | Project dependencies |
| `history.json` | Monitoring run history |
| `uptime.csv` | Website uptime records |
| `health_log.txt` | Saved system health reports |
| `alerts.log` | Timestamped alert and recovery logs |
| `status.html` | Generated HTML monitoring dashboard |

## Project Outcome

PySentinel integrates system health monitoring, website uptime tracking, configurable monitoring thresholds, continuous scheduled monitoring, automated failure alerts, recovery notifications, HTML dashboard generation, and automated testing into a single Python application.

The project demonstrates practical implementation of Python, OOP, exception handling, configuration management, data logging, automation, and software testing.
