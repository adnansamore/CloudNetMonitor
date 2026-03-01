import os
import socket
import sys
import time
from typing import Any, Dict

import psutil
import requests
from requests.exceptions import RequestException


def collect_metrics(node_name: str) -> Dict[str, Any]:
    """Collect basic system metrics for the given node."""
    return {
        "node": node_name,
        "cpu": psutil.cpu_percent(interval=0.5),
        "memory": psutil.virtual_memory().percent,
        "network": psutil.net_io_counters().bytes_sent,
    }


def send_metrics(server_url: str, payload: Dict[str, Any]) -> None:
    """Send metrics to the backend server, handling common request errors."""
    try:
        response = requests.post(
            f"{server_url}/metrics",
            json=payload,
            timeout=5,
        )
        response.raise_for_status()
    except RequestException as exc:
        print(f"[agent] Failed to send metrics: {exc}")


def main() -> None:
    server = os.getenv("CLOUDNETMONITOR_SERVER", "http://localhost:8000")

    # node name can come from CLI first, then env var, then hostname
    if len(sys.argv) > 1:
        node = sys.argv[1]
    else:
        node = os.getenv("CLOUDNETMONITOR_NODE", socket.gethostname())

    interval = float(os.getenv("CLOUDNETMONITOR_INTERVAL", "2"))

    print(f"[agent] Starting metrics sender to {server} as node '{node}' every {interval}s")

    while True:
        payload = collect_metrics(node)
        send_metrics(server, payload)
        time.sleep(interval)


if __name__ == "__main__":
    main()