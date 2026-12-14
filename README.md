# System Resource Monitor

Monitors CPU and RAM usage, prints threshold alerts, lists the top 5 memory processes, and appends snapshots to `monitor.log`.

## Requirements
- Python 3
- `pip install psutil`

## How to Run
```powershell
py .\monitor.py
```

Press Ctrl + C to stop. `monitor.log` is created automatically on first run and ignored by Git.
