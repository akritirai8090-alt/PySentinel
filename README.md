# PySentinel – System Health & Website Uptime Monitoring Tool

## About the Project

PySentinel is a Python-based monitoring application designed to monitor local system health and website availability. It combines object-oriented programming, configurable monitoring thresholds, automated error handling, and data logging to generate useful monitoring reports.

The project was developed incrementally across three weeks, integrating system monitoring with website uptime tracking.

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

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- Requests
- JSON
- CSV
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

The application handles website request failures without terminating the complete monitoring process.

## Project Files

| File | Description |
|---|---|
| `monitor.py` | Week 1 system monitoring functionality |
| `main.py` | Main application integrating monitoring checks |
| `checks.py` | OOP system checks and WebsiteCheck |
| `config.py` | JSON configuration loader |
| `config.json` | Monitoring thresholds and website settings |
| `requirements.txt` | Project dependencies |
| `history.json` | Monitoring run history |
| `uptime.csv` | Website uptime records |
| `health_log.txt` | Saved system health reports |

## Project Outcome

PySentinel integrates system health monitoring and website uptime tracking into a single Python application. It demonstrates practical implementation of OOP, configuration management, exception handling, data logging, and monitoring reports.