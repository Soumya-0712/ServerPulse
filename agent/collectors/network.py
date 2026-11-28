from pathlib import Path

PROC_NET_DEV = Path("/proc/net/dev")


def read_network_stats() -> dict:
    interfaces = {}

    with PROC_NET_DEV.open() as file:
        lines = file.readlines()


    for line in lines[2:]:
        if ":" not in line:
            continue

        iface,stats = line.split(":",1)
        values = [int(value) for value in stats.split()]


        if len(values) < 16:
            continue

        interfaces[iface.strip()] = {
            "rx_bytes": values[0],
            "rx_packets": values[1],
            "rx_errors": values[2],
            "rx_drops": values[3],
            "tx_bytes": values[8],
            "tx_packets": values[9],
            "tx_errors": values[10],
            "tx_drops": values[11],
            }

    return interfaces


def get_network_metrics(previous: dict | None = None, interval: float = 1.0)-> dict:
    
    current = read_network_stats()

    interfaces={}

    for name,stats in current.items():
        result = stats.copy()

        result["rx_bytes_per_second"] = None
        result["tx_bytes_per_second"] = None


        if previous and name in previous:
            rx_delta = stats["rx_bytes"] - previous[name]["rx_bytes"]
            tx_delta = stats["tx_bytes"] - previous[name]["tx_bytes"]

            if rx_delta >= 0 and tx_delta >= 0:
                result["rx_bytes_per_second"] = round(rx_delta / interval,2)
                result["tx_bytes_per_second"] = round(tx_delta / interval,2)

        interfaces[name] = result

    return interfaces
