import shutil
from pathlib import Path

def get_disk_metrics(path: str = "/") -> dict:
    
    usage = shutil.disk_usage(path)

    total = usage.total
    used = usage.used
    free = usage.free

    usage_percent = (used / total) * 100 if total else 0

    return {
        "path": str(Path(path).resolve()),
        "total_bytes": total,
        "used_bytes": used,
        "free_bytes": free,
        "usage_percent": round(usage_percent,2),
        }
