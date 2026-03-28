import docker
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

client = docker.from_env()

containers = client.containers.list()

for c in containers:
    logging.info(f"Logs from {c.name}:")
    logs = c.logs(tail=10)
    print(logs.decode())