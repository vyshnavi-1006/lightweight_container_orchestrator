import time
from orchestrator.namespace_runner import NamespaceRunner

MAX_RESTARTS = 1

if __name__ == "__main__":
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

    print("[INFO] Restart limit reached. Orchestrator exiting.")
import time
from orchestrator.namespace_runner import NamespaceRunner
from orchestrator.cgroup_manager import CgroupManager

if __name__ == "__main__":
    print("[INFO] Starting CPU-limited container")

    process = NamespaceRunner.run(
        ["bash", "-c", "echo INSIDE_CONTAINER_PID=$$ && yes > /dev/null"]
    )

    # Attach container process to CPU-limited cgroup
    CgroupManager.add_process(process.pid)

    print("[INFO] Container attached to CPU cgroup")

    time.sleep(60)

    print("[INFO] Stopping orchestrator")
