import os
from pathlib import Path

PROC_ROOT = Path("/proc")

PAGE_SIZE = os.sysconf("SC_PAGE_SIZE")

def read_process_stat(pid:int) -> dict | None:
    
    proc_stat_path = PROC_ROOT / str(pid) / "stat"
    
    try:
        content = proc_stat_path.read_text()

        closing_param = content.rfind(")")

        if closing_param == -1:
            return None

        name = content[content.find("(")+1:closing_param]

        fields = content[closing_param + 1:].split()


        if(len(fields) < 22):
            return None

        state = fields[0]
        ppid = int(fields[1])

        stime = int(fields[11])

        ptime = int(fields[12])

        rss_pages = int(fields[21])


        return {
            "pid": pid,
            "name": name,
            "state": state,
            "ppid": ppid,
            "cpu_time_ticks": stime + ptime,
            "memory_rss_bytes": rss_pages * PAGE_SIZE,
            }


    except(OSError,ValueError):
        return None


def get_process_metrics(limit: int = 10) -> dict:
    
    processes = []
    total_seen = 0

    for entry in PROC_ROOT.iterdir():
        if not entry.name.isdigit():
            continue


        process = read_process_stat(int(entry.name))
        
        if process is not None:
            total_seen += 1
            processes.append(process)

    processes.sort(
        key=lambda process:process["memory_rss_bytes"],
        reverse=True
        )

    return {
        "process_count": total_seen,
        "top_processes": processes[:limit]
        }
