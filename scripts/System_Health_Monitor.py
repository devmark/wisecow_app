import psutil
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(
    filename="system_health.log",
    level=logging.WARNING,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Threshold values
CPU_THRESHOLD = 80
MEMORY_THRESHOLD = 85
DISK_THRESHOLD = 90
PROCESS_THRESHOLD = 300

# Alert function
def send_alert(message):
    print(f"ALERT: {message}")
    logging.warning(message)

# Collect system metrics
cpu = psutil.cpu_percent(interval=1)
memory = psutil.virtual_memory().percent
disk = psutil.disk_usage("/").percent
processes = len(psutil.pids())

# Display system health report
print("===== System Health Report =====")
print("Date:", datetime.now())
print(f"CPU Usage: {cpu}%")
print(f"Memory Usage: {memory}%")
print(f"Disk Usage: {disk}%")
print(f"Running Processes: {processes}")

# Check thresholds
if cpu > CPU_THRESHOLD:
    send_alert("High CPU usage!")

if memory > MEMORY_THRESHOLD:
    send_alert("High memory usage!")

if disk > DISK_THRESHOLD:
    send_alert("High disk usage!")

if processes > PROCESS_THRESHOLD:
    send_alert("Too many processes!")

print("================================")