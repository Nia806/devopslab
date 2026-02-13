import time
import schedule
from datetime import datetime

def task1():
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Task 1: Backup files")
def task2():
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Task 2: Clean temporary files")
def task3():
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Task 3: Check system resources")
def task4():
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Task 4: Generate report")

schedule.every(10).seconds.do(task1)
schedule.every(15).seconds.do(task2)
schedule.every(20).seconds.do(task3)
schedule.every(30).seconds.do(task4)

print("Task Scheduler Started")
print("Press Ctrl+C to stop\n")

try:
    while True:
        schedule.run_pending()
        time.sleep(1)
except KeyboardInterrupt:
    print("\nScheduler stopped")