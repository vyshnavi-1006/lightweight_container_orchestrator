# Lightweight Container Orchestrator

A minimal Python-based container orchestration tool that leverages Linux **namespaces** and **cgroups** to isolate, monitor, and manage processes efficiently. Designed for learning and experimentation with Linux process isolation and resource management.

---

## Features

- **Process Isolation**: Uses Linux namespaces (`PID`, `mount`, `network`) to create isolated execution environments for processes.  
- **Resource Limiting**: Controls CPU and memory usage using cgroups (`cpu.max`, `memory.max`).  
- **Health Monitoring**: Periodically checks if container processes are alive and restarts them if necessary.  
- **Lightweight**: Pure Python implementation with minimal dependencies, ideal for learning purposes.

---

## Usage

- Run the orchestrator with sudo to allow namespace and cgroup operations:
```bash
sudo python3 src/main.py
```
