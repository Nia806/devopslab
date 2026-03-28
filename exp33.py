import psutil
import docker
import time
import os

client = docker.from_env()

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

while True:
    clear()

    print("=== SYSTEM MONITOR ===")
    print(f"CPU Usage: {psutil.cpu_percent()}%")
    print(f"Memory Usage: {psutil.virtual_memory().percent}%")

    print("\n=== DOCKER CONTAINERS ===")
    containers = client.containers.list()

    if not containers:
        print("No running containers")

    for c in containers:
        print(f"{c.name} | {c.status}")

    time.sleep(3)