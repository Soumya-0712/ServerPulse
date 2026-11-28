import logging
import socket
import time

from datetime import datetime,timezone

from agent.config import (
    COLLECTION_INTERVAL_SECONDS,
    MAX_PROCESSES,
    DISK_PATH,
    AGENT_VERSION,
)

from agent.collectors.cpu import(
    get_cpu_metrics,
    read_cpu_times,
)

from agent.collectors.memory import get_memory_metrics
from agent.collectors.load import get_load_metrics
from agent.collectors.disk import get_disk_metrics

from agent.collectors.network import(
    get_network_metrics,
    read_network_stats,
)

from agent.collectors.process import get_process_metrics

from agent.services.reporter import print_snapshot


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)

logger = logging.getLogger("serverpulse")

def collect_snapshot(
    previous_cpu: dict,
    previous_network: dict,
    elapsed_seconds: float,
    ) -> tuple[dict,dict,dict]:


    cpu = get_cpu_metrics(previous_cpu)

    memory = get_memory_metrics()

    load = get_load_metrics()

    disk = get_disk_metrics()

    network = get_network_metrics(
        previous_network,
        elapsed_seconds,
    )

    processes = get_process_metrics(MAX_PROCESSES)

    snapshot = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "hostname": socket.gethostname(),
        "agent_version": AGENT_VERSION,
        "metrics":{
            "cpu":cpu,
            "memory":memory,
            "load":load,
            "disk":disk,
            "network":network,
            "processes": processes,
            },
        }


    return snapshot,cpu["cpu_times"],network


def main() -> None:
    logger.info("Starting ServerPulse monitoring agent")

    previous_cpu = read_cpu_times()

    previous_network = read_network_stats()


    previous_sample_time = time.monotonic()

    logger.info(
        "Collection interval: %s seconds",
        COLLECTION_INTERVAL_SECONDS,
    )

    try:
        while True:
            time.sleep(COLLECTION_INTERVAL_SECONDS)

            current_sample_time = time.monotonic()

            elapsed_seconds = (
            current_sample_time - previous_sample_time
            )


            try:
                snapshot,previous_cpu,previous_network = (
                    collect_snapshot(
                        previous_cpu,
                        previous_network,
                        elapsed_seconds,
                    )
                )

                print_snapshot(snapshot)


                previous_sample_time = current_sample_time


            except Exception:
                logger.exception("Failed to collect system snapshot.")


    except KeyboardInterrupt:
        logger.info("Stopping ServerPulse Monitoring Agent.")

if __name__ == "__main__":
    main()


