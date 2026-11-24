
# PySentinel – System Health Monitoring Tool

## About the Project

PySentinel is a Python-based system monitoring tool that generates system health reports and monitors disk space, folder size, and large files using Object-Oriented Programming.

## Features

### Week 1 Features
- Checks total, used, and free disk space.
- Calculates folder size.
- Finds the top 5 largest files.
- Converts bytes into readable units (KB, MB, GB).
- Saves system health reports in health_log.txt.

### Week 2 Features
- Object-Oriented Programming using classes.
- Disk Space Monitoring.
- Folder Size Monitoring.
- Large File Detection.
- Configurable thresholds using config.json.
- Colored terminal output (OK, WARN, FAIL).
- Saves monitoring history in history.json.
- Keeps the last 50 monitoring runs.
- Displays total runs and failures using --summary.

## Technologies Used

- Python
- Object-Oriented Programming
- OS Module
- Shutil Module
- JSON
- Datetime Module
- Argparse Module

## How to Run

Open the project folder in VS Code.

Open the terminal.

### Normal Monitoring

python main.py

### View Monitoring Summary

python main.py --summary

### Week 1 Version

python monitor.py

## Project Files

- monitor.py – Week 1 monitoring program.
- monitor_week1_backup.py – Backup of Week 1 program.
- main.py – Main Week 2 program.
- checks.py – Monitoring check classes.
- config.py – Configuration loader.
- config.json – Monitoring thresholds.
- history.json – Saved monitoring history.
- health_log.txt – Week 1 saved health reports.
- README.md – Project documentation.
