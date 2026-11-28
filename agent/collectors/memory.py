from pathlib import Path

MEM_INFO = Path("/proc/meminfo")


def read_memory_info() -> dict :
    
    memory = {}

    with MEM_INFO.open() as file:
        for line in file:
            key,value = line.split(":",1)


            parts = value.split()

            if parts:
                memory[key] = int(parts[0])


    return memory


def get_memory_metrics() -> dict:
    
    memory = read_memory_info()

    available_mem = memory["MemAvailable"]

    total_mem = memory["MemTotal"]

    free_mem = memory["MemFree"]

    used = total_mem - available_mem

    usage_percent = (used / total_mem) * 100 if total_mem else 0

    return{
        "total_memory_kb": total_mem,
        "free_memory_kb": free_mem,
        "used_memory_kb": used,
        "available_memory_kb": available_mem,
        "memory_usage_percentage": round(usage_percent,2),
        "total_swap_memory_kb": memory.get("SwapTotal",0),
        "free_swap_memory_kb": memory.get("SwapFree",0),
        }
