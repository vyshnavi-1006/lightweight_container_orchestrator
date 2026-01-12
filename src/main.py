"""
main.py - Lightweight Container Orchestrator

This script demonstrates:
1. Restartable isolated containers using Linux namespaces
2. CPU-limited containers using cgroups

Author: Vyshnavi M
"""

import time
from orchestrator.namespace_runner import NamespaceRunner
from orchestrator.cgroup_manager import CgroupManager

# Maximum times to restart a container if it exits unexpectedly
MAX_RESTARTS = 1

def run_restartable_container():
    """
    Runs a container process in an isolated namespace with health monitoring.
    Restarts the container if it exits, up to MAX_RESTARTS times.
    """
    restarts = 0

    while restarts <= MAX_RESTARTS:
        print(f"[INFO] Starting container (attempt {restarts + 1})")

        # Run a simple bash command in a new namespace
        process = NamespaceRunner.run(
            ["bash", "-c", "echo INSIDE_CONTAINER_PID=$$ && sleep 3"]
        )

        # Monitor container health
        while True:
            status = process.poll()
            if status is not None:
                print("[WARN] Container exited with code:", status)
                break

            print("[INFO] Container healthy")
            time.sleep(1)

        restarts += 1

    print("[INFO] Restart limit reached. Orchestrator exiting restartable container block.")


def run_cpu_limited_container(duration=60):
    """
    Runs a CPU-intensive process attached to a CPU-limited cgroup.
    
    Args:
        duration (int): Number of seconds to keep the container running
    """
    print("[INFO] Starting CPU-limited container")

    # Run a CPU-intensive process (yes > /dev/null) in a new namespace
    process = NamespaceRunner.run(
        ["bash", "-c", "echo INSIDE_CONTAINER_PID=$$ && yes > /dev/null"]
    )

    # Attach the container process to the CPU-limited cgroup
    CgroupManager.add_process(process.pid)
    print("[INFO] Container attached to CPU cgroup")

    # Keep container running for a specified duration
    time.sleep(duration)
    print("[INFO] CPU-limited container finished")


if __name__ == "__main__":
    # Run the restartable container block
    run_restartable_container()

    # Run the CPU-limited container block (runs for 60 seconds by default)
    run_cpu_limited_container(duration=60)

    print("[INFO] Orchestrator exiting completely")

