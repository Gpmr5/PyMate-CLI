import os
import sys
import platform
import psutil

from datetime import datetime
from pathlib import Path


class SystemService:
    pass

    def systemInfo(self):
        os_name = platform.system()
        architecture = platform.machine()
        hostname = platform.node()

        os_release = platform.freedesktop_os_release()
        distribution = os_release.get("PRETTY_NAME", "Unknown")

        return (
            f"Operating System: {os_name}\n"
            f"Distribution: {distribution}\n"
            f"Architecture: {architecture}\n"
            f"Hostname: {hostname}"
        )
        
    def cpuInfo(self):
        physical = psutil.cpu_count(logical=False)
        logical = psutil.cpu_count(logical=True)

        usage = psutil.cpu_percent(interval=1)

        return (
            "CPU Information:\n"
            f"Physical Cores: {physical}\n"
            f"Logical Cores: {logical}\n"
            f"CPU Usage: {usage}%"
        )
        
    def memoryInfo(self):
        memory = psutil.virtual_memory()

        gb = 1024 ** 3

        return (
            "Memory Information:\n"
            f"Total: {memory.total / gb:.2f} GiB\n"
            f"Available: {memory.available / gb:.2f} GiB\n"
            f"Used: {memory.used / gb:.2f} GiB\n"
            f"Usage: {memory.percent}%"
        )
        
    def diskInfo(self):
        disk = psutil.disk_usage("/")

        gb = 1024 ** 3

        return (
            "Disk Information (/):\n"
            f"Total: {disk.total / gb:.2f} GiB\n"
            f"Used: {disk.used / gb:.2f} GiB\n"
            f"Free: {disk.free / gb:.2f} GiB\n"
            f"Usage: {disk.percent}%"
        )
    
    def systemUptime(self):
        boot_time = psutil.boot_time()

        uptime_seconds = (
            datetime.now().timestamp() - boot_time
        )

        days = int(uptime_seconds // 86400)
        hours = int((uptime_seconds % 86400) // 3600)
        minutes = int((uptime_seconds % 3600) // 60)

        return (
            "System Uptime:\n"
            f"{days} days, {hours} hours, {minutes} minutes"
        )
    
    def pythonInfo(self):
        return (
            f"Python Version: {platform.python_version()}\n"
            f"Executable: {sys.executable}"
        )
    
    def currentDirectory(self):
        return f"Current Directory: {Path.cwd()}"
    
    def networkInfo(self):
        interfaces = psutil.net_if_addrs()

        result = "Network Interfaces:\n"

        for name, addresses in interfaces.items():
            result += f"\n{name}:\n"

            for address in addresses:
                if address.family.name in ("AF_INET", "AF_INET6"):
                    result += f"  {address.address}\n"

        return result
    
    def processInfo(self):
        result = "Running Processes:\n"

        processes = []

        for proc in psutil.process_iter(
            ["pid", "name", "memory_percent"]
        ):
            try:
                processes.append(proc.info)
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue

        processes.sort(
            key=lambda p: p["memory_percent"] or 0,
            reverse=True
        )

        for proc in processes[:10]:
            result += (
                f"PID: {proc['pid']} | "
                f"Name: {proc['name']} | "
                f"Memory: {(proc['memory_percent'] or 0):.2f}%\n"
            )

        return result
    
    