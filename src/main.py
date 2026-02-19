"""
main.py - Lightweight Container Orchestrator

This script demonstrates:
1. Restartable isolated containers using Linux namespaces
2. CPU-limited containers using cgroups with proper kernel enforcement

Author: Vyshnavi M
"""

import os
import time
import signal
import subprocess
from orchestrator.namespace_runner import NamespaceRunner
from orchestrator.cgroup_manager import CgroupManager

MAX_RESTARTS = 1


# ---------------------------------------------------
# Utility: Kill any leftover "yes" processes safely
# ---------------------------------------------------
def cleanup_previous_yes():
    """
    Ensures no leftover CPU-hogging processes exist.
    Prevents manual pkill usage.
    """
    try:
        subprocess.run(
            ["pkill", "-f", "^yes$"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
    except Exception:
        pass


# ---------------------------------------------------
# Restartable Namespace Demo
# ---------------------------------------------------
def run_restartable_container():
    """
    Runs a container process in an isolated namespace
    and restarts it if it exits.
    """
    restarts = 0

    while restarts <= MAX_RESTARTS:
        print(f"[INFO] Starting container (attempt {restarts + 1})")

        process = NamespaceRunner.run(
            ["bash", "-c", "echo INSIDE_CONTAINER_PID=$$ && sleep 3"]
        )

        while True:
            status = process.poll()
            if status is not None:
                print("[WARN] Container exited with code:", status)
                break

            print("[INFO] Container healthy")
            time.sleep(1)

        restarts += 1

    print("[INFO] Restart limit reached.")


# ---------------------------------------------------
# CPU Limited Container (Kernel-level correct version)
# ---------------------------------------------------
def run_cpu_limited_container(duration=10):
    """
    Runs a CPU-intensive process attached to a CPU-limited cgroup.
    Uses preexec_fn to guarantee correct PID attachment.
    """

    print("[INFO] Starting CPU-limited container")

    # Cleanup any old yes processes
    cleanup_previous_yes()

    # 1️⃣ Setup CPU cgroup (20% CPU)
    cgroup_path = CgroupManager.setup_cpu_limit(
        quota="20000",
        period="100000"
    )

    def attach_to_cgroup():
        """
        Runs in child process BEFORE exec.
        Ensures correct PID is added to cgroup.
        """
        with open(os.path.join(cgroup_path, "cgroup.procs"), "w") as f:
            f.write(str(os.getpid()))

    # 2️⃣ Start CPU-heavy process
    process = subprocess.Popen(
        ["yes"],
        stdout=subprocess.DEVNULL,
        preexec_fn=attach_to_cgroup
    )

    print(f"[INFO] Container PID: {process.pid}")
    print("[INFO] Container attached to CPU cgroup")

    try:
        time.sleep(duration)
    finally:
        # 3️⃣ Ensure clean shutdown
        process.terminate()
        try:
            process.wait(timeout=3)
        except subprocess.TimeoutExpired:
            process.kill()

    print("[INFO] CPU-limited container finished")


# ---------------------------------------------------
# MAIN
# ---------------------------------------------------
if __name__ == "__main__":

    # Restartable container demo (enabled)
    run_restartable_container()

    # CPU limited container demo
    run_cpu_limited_container(duration=10)

    print("[INFO] Orchestrator exiting completely")
