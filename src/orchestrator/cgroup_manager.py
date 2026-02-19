import os

class CgroupManager:
    CGROUP_ROOT = "/sys/fs/cgroup"
    CGROUP_NAME = "lco_cpu_limit"

    @classmethod
    def setup_cpu_limit(cls, quota="20000", period="100000"):
        """
        Create cgroup, enable CPU controller, and set cpu.max
        """
        cgroup_path = os.path.join(cls.CGROUP_ROOT, cls.CGROUP_NAME)

        # 1️⃣ Enable cpu controller in root if not enabled
        subtree_control = os.path.join(cls.CGROUP_ROOT, "cgroup.subtree_control")

        with open(subtree_control, "r+") as f:
            content = f.read()
            if "+cpu" not in content:
                f.write("+cpu")

        # 2️⃣ Create cgroup directory
        os.makedirs(cgroup_path, exist_ok=True)

        # 3️⃣ Set CPU quota
        cpu_max_path = os.path.join(cgroup_path, "cpu.max")
        with open(cpu_max_path, "w") as f:
            f.write(f"{quota} {period}")

        return cgroup_path

    @staticmethod
    def add_process(cgroup_path, pid):
        """
        Attach process to cgroup
        """
        procs_path = os.path.join(cgroup_path, "cgroup.procs")
        with open(procs_path, "w") as f:
            f.write(str(pid))
