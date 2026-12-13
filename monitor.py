import time
import psutil
from datetime import datetime

def snapshot(cpu_warn=80.0, mem_warn=85.0):
    cpu = psutil.cpu_percent(interval=1)
    mem = psutil.virtual_memory().percent
    print(f"CPU: {cpu}% | Memory: {mem}%")

    if cpu >= cpu_warn:
        print(f"ALERT: CPU hit {cpu}% (limit {cpu_warn}%)")
    if mem >= mem_warn:
        print(f"ALERT: MEMORY hit {mem}% (limit {mem_warn}%)")


    procs = []
    for proc in psutil.process_iter(["pid", "name", "memory_percent"]):
        try:
            procs.append(proc.info)
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    top_procs = sorted(
    procs,
    key=lambda p: p.get("memory_percent") or 0.0,
    reverse=True, 
    )[:5]

    print("Top 5 memory processes:")
    proc_lines = ["Top 5 memory processes:"]
    for p in top_procs:
     name = p.get("name") or "unknown"
     pid = p.get("pid")
     mem_pct = p.get("memory_percent") or 0.0
     proc_line = f"  {name} (PID {pid}): {mem_pct:.1f}%"
     print(proc_line)
     proc_lines.append(proc_line)

    timestamp = datetime.now().strftime("%Y-%m-%d  %H:%M:%S")
    header = f"[{timestamp}] CPU: {cpu}% | Memory: {mem}%"
    entry = "\n".join([header, *proc_lines]) + "\n"

    with open("monitor.log", "a", encoding="utf-8") as f:
        f.write(entry)
        f.flush()


if __name__ == "__main__":
    try:
        while True:
            snapshot()
            time.sleep(2)
    except KeyboardInterrupt:
        print("\nStopped cleanly.")


##py .\monitor.py