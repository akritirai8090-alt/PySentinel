# PySentinel – System Health Monitoring Tool

## About the Project

PySentinel is a Python-based system monitoring tool that generates system health reports and monitors disk space, folder size, large files, and recently modified files.

The project uses Object-Oriented Programming (OOP) and JSON-based configuration to perform automated system monitoring.

## Features

### Week 1 Features
- Checks total, used, and free disk space.
- Calculates folder size.
- Finds the top 5 largest files.
- Converts bytes into readable units (KB, MB, GB).
- Saves system health reports in `health_log.txt`.

### Week 2 Features
- Object-Oriented Programming using classes.
- Disk Space Monitoring.
- Folder Size Monitoring.
- Large File Detection.
- File Age Check (recently modified files).
- Configurable thresholds using `config.json`.
- Colored terminal output (OK, WARN, FAIL).
- Saves monitoring history in `history.json`.
- Keeps the last 50 monitoring runs.
- Displays total runs and failures using `--summary`.

## Technologies Used

- Python
- Object-Oriented Programming
- OS Module
- Shutil Module
- JSON
- Datetime Module
- Argparse Module

## How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run the following command:

### Week 1 Version

```bash
python monitor.py
```

### Week 2 Version – Normal Monitoring

```bash
python main.py
```

### View Monitoring Summary

```bash
python main.py --summary
```

## Project Files

- `monitor.py` – Week 1 monitoring program.
- `main.py` – Main Week 2 program.
- `checks.py` – Monitoring check classes.
- `config.py` – Configuration loader.
- `config.json` – Monitoring thresholds.
- `history.json` – Saved monitoring history.
- `health_log.txt` – Week 1 saved health reports.
- `test_folder/` – Folder used for testing.
- `README.md` – Project documentation.
- `.gitignore` – Files excluded from Git tracking.