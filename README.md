# Lightweight Container Orchestrator

A minimal Python-based container orchestration tool that demonstrates core Linux container primitives using:
- Namespaces (PID isolation)
- cgroups v2 (CPU throttling via CFS bandwidth control)
- Basic restart policy
- Health monitoring

This project is built for learning low-level container internals similar to how Docker and container runtimes work under the hood.

---

## Features

- **PID Namespace Isolation**: Runs containers in isolated PID namespaces so processes see themselves as PID 1.
- **Automatic Restart Policy**: Monitors container health and restarts exited containers up to a defined limit.
- **CPU Resource Limiting (cgroup v2)**: Enforces CPU quotas using cpu.max and attaches processes to a dedicated cgroup.
- **Health Monitoring**: Periodically checks container liveness and logs status updates.
- **Automatic Cleanup**: Ensures no orphan or runaway processes remain after container exit.

---

## Usage

- Run the orchestrator with sudo to allow namespace and cgroup operations:
```bash
sudo python3 src/main.py
```
