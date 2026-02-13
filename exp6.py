import psutil
import time

def monitor_system():
    print("System Monitoring")
    print("=" * 50)
    
    cpu_percent = psutil.cpu_percent(interval=1)
    print(f"CPU Usage: {cpu_percent}%")
    
    cpu_count = psutil.cpu_count(logical=True)
    print(f"CPU Count (Logical): {cpu_count}")
    
    memory = psutil.virtual_memory()
    print(f"\nMemory Usage: {memory.percent}%")
    print(f"Total Memory: {memory.total / (1024**3):.2f} GB")
    print(f"Available Memory: {memory.available / (1024**3):.2f} GB")
    print(f"Used Memory: {memory.used / (1024**3):.2f} GB")
    
    disk = psutil.disk_usage('/')
    print(f"\nDisk Usage: {disk.percent}%")
    print(f"Total Disk: {disk.total / (1024**3):.2f} GB")
    print(f"Used Disk: {disk.used / (1024**3):.2f} GB")
    print(f"Free Disk: {disk.free / (1024**3):.2f} GB")

monitor_system()