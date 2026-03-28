import docker
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

client = docker.from_env()

logging.info("Stopping and removing stopped containers...")

containers = client.containers.list(all=True)
for c in containers:
    if c.status == "exited":
        logging.info(f"Removing container: {c.name}")
        c.remove()

logging.info("Removing dangling images...")

images = client.images.list()
for img in images:
    if not img.tags:
        logging.info(f"Removing image: {img.id}")
        client.images.remove(img.id)

logging.info("Pruning unused resources...")
client.containers.prune()
client.images.prune()

logging.info("Cleanup completed")