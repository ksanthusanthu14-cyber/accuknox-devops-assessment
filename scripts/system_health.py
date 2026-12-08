
import os
import sys
import logging
from datetime import datetime

import psutil

# Configure logging
os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/system_health.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 80
DISK_THRESHOLD = 85


def check_system_health():
    print("\n========== SYSTEM HEALTH MONITOR ==========")
    print("Timestamp:", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    # CPU monitoring
    cpu_usage = psutil.cpu_percent(interval=1)

    # Memory monitoring
    memory = psutil.virtual_memory()
    memory_usage = memory.percent

    # Disk monitoring
    disk = psutil.disk_usage(os.path.abspath(os.sep))
    disk_usage = disk.percent

    print(f"\nCPU Usage:    {cpu_usage}%")
    print(f"Memory Usage: {memory_usage}%")
    print(f"Disk Usage:   {disk_usage}%")

    issues = []

    if cpu_usage > CPU_THRESHOLD:
        issues.append("High CPU usage")

    if memory_usage > MEMORY_THRESHOLD:
        issues.append("High memory usage")

    if disk_usage > DISK_THRESHOLD:
        issues.append("High disk usage")

    if issues:
        status = "WARNING"
        print("\nStatus: WARNING")

        for issue in issues:
            print("Alert:", issue)
            logging.warning(issue)

    else:
        status = "HEALTHY"
        print("\nStatus: HEALTHY")
        logging.info("All system health checks passed")

    print("===========================================\n")

    return status


if __name__ == "__main__":
    status = check_system_health()
    sys.exit(1 if status == "WARNING" else 0)
