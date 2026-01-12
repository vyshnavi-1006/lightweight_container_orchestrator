import subprocess
from typing import List


class ProcessManager:
    """
    Manages the lifecycle of Linux processes.
    """

    def __init__(self):
        self.processes: List[subprocess.Popen] = []

    def start(self, command: List[str]) -> subprocess.Popen:
        process = subprocess.Popen(command)
        self.processes.append(process)
        print(f"[INFO] Started process PID={process.pid}")
        return process

    def monitor(self):
        for process in self.processes:
            if process.poll() is not None:
                print(f"[WARN] Process PID={process.pid} exited")

    def stop_all(self):
        for process in self.processes:
            if process.poll() is None:
                process.terminate()
                print(f"[INFO] Stopped process PID={process.pid}")
