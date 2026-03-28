import docker
import time
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

client = docker.from_env()

while True:
    containers = client.containers.list(all=True)

    logging.info("=== Containers ===")

    if not containers:
        logging.info("No containers found")

    for c in containers:
        logging.info(f"ID: {c.short_id} | Name: {c.name} | Status: {c.status}")

    time.sleep(5)