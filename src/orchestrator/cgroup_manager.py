class CgroupManager:
    """
    Manages cgroup v2 resource limits.
    """

    CGROUP_PATH = "/sys/fs/cgroup/lco_cpu_limit"

    @staticmethod
    def add_process(pid: int):
        with open(f"{CgroupManager.CGROUP_PATH}/cgroup.procs", "w") as f:
            f.write(str(pid))
