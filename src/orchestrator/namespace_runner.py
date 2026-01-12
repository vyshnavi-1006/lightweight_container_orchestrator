import subprocess
from typing import List


class NamespaceRunner:
    """
    Runs a command inside a Linux PID namespace.
    """

    @staticmethod
    def run(command: List[str]) -> subprocess.Popen:
        full_command = [
            "unshare",
            "--pid",
            "--fork",
            "--mount-proc"
        ] + command

        return subprocess.Popen(full_command)
