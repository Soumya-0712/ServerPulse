from pathlib import Path

PROC_LOAD = Path("/proc/loadavg")

def get_load_metrics() -> dict:
    
    with PROC_LOAD.open() as file:
        values = file.read().split()


    if len(values) < 5:
        raise ValueError("Invalid /proc/loadavg contents")


    runnable,total = map(int,values[3].split("/"))

    return{
        "load_1m": float(values[0]),
        "load_5m": float(values[1]),
        "load_15m": float(values[2]),
        "runnable_tasks": runnable,
        "total_tasks": total,
        "last_pid": int(values[4]),
        }
