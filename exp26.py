import docker
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

client = docker.from_env()

path = r"C:/Users/Nihalika Raj Sharma/OneDrive/Desktop/THANKYOU/devops_lab/devopslab"

logging.info("Building lightweight Python Docker image...")

image, logs = client.images.build(path=path, tag="python-slim-image")

for log in logs:
    if 'stream' in log:
        logging.info(log['stream'].strip())

logging.info("Build complete")