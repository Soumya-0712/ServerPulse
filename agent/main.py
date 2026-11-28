"""ServerPulse monitoring agent - initial collector test."""

import json
import time

from collectors.cpu import get_cpu_metrics,read_cpu_times
from collectors.memory import get_memory_metrics
from collectors.load import get_load_metrics

def collect_snapshot(previous_cpu):
    
    cpu = get_cpu_metrics(previous_cpu)

    return {
        "cpu": cpu,
        "memory": get_memory_metrics(),
        "load": get_load_metrics(),
        }

def main():

    previous_cpu = read_cpu_times()
    print("ServerPulse collector started")
    
    try:
        while(True):
            time.sleep(2)
            snapshot = collect_snapshot(previous_cpu)
            print(json.dumps(snapshot,indent=4))
            previous_cpu = snapshot["cpu"]["cpu_times"]
    except KeyBoardInterrupt:
        print("\nServerPulse collector stopped cleanly")

if __name__ == "__main__":
    main()
