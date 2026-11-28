from pathlib import Path

PROC_STAT = Path("/proc/stat")

CPU_FIELDS = (
             "user",
             "nice",
             "system",
             "idle",
             "iowait",
             "irq",
             "softirq",
             "steal",
             "guest",
             "guest_nice"
             )


def read_cpu_times() -> dict:
    
    with PROC_STAT.open() as file:
        
        for line in file:

            if(line.startswith("cpu ")):

                values = [int(value) for value in line.split()[1:]]

                if(len(values) < 8):
                    raise ValueError("Incomplete CPU statistics")


                values += [0] * (len(CPU_FIELDS) - len(values))

                return dict(zip(CPU_FIELDS,values))
    
    raise RuntimeError("Aggregate CPU statistics not found")


def calculate_cpu_usage(previous:dict,current:dict) -> float:
    
    TOTAL_PREVIOUS_TIME = sum(previous[field] for field in CPU_FIELDS[:8]
    )
    TOTAL_CURRENT_TIME = sum(current[field] for field in CPU_FIELDS[:8])
    
    IDLE_PREVIOUS = previous["iowait"] + previous["idle"]
    IDLE_CURRENT = current["iowait"] + current["idle"]

    TOTAL_DELTA = TOTAL_CURRENT_TIME - TOTAL_PREVIOUS_TIME
    TOTAL_IDLE = IDLE_CURRENT - IDLE_PREVIOUS

    if TOTAL_DELTA <= 0.0:
        return 0.0

    USAGE = ((TOTAL_DELTA - TOTAL_IDLE)/TOTAL_DELTA) * 100

    return round(max(0.0,min(100.0,USAGE)),2)

def get_cpu_metrics(previous:dict | None = None) -> dict:

    current = read_cpu_times()

    if previous is None:
        usage = None
    else:
        usage = calculate_cpu_usage(previous,current)
    return {
        "usage_percentage": usage,
        "cpu_times": current,
    }
