import os
import docker
import subprocess
import logging
import time

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

repo_path = r"C:/Users/Nihalika Raj Sharma/OneDrive/Desktop/THANKYOU/devops_lab/devopslab"
docker_client = docker.from_env()
image_name = "devops-app:latest"

# 1. SCM: Pull latest changes
logging.info("Pulling latest code from Git...")
subprocess.run(["git", "pull"], cwd=repo_path)

# 2. CI: Run basic tests
logging.info("Running CI tests...")
test_result = subprocess.run(["python", "-m", "unittest", "discover", "-s", "tests"], cwd=repo_path)
if test_result.returncode != 0:
    logging.error("CI tests failed. Aborting pipeline.")
    exit(1)
logging.info("CI tests passed.")

# 3. Build Docker image
logging.info("Building Docker image...")
docker_client.images.build(path=repo_path, tag=image_name)
logging.info(f"Docker image {image_name} built successfully.")

# 4. Deploy container
logging.info("Deploying Docker container...")
# Stop existing container if running
for c in docker_client.containers.list(all=True):
    if c.name == "devops-container":
        logging.info("Stopping existing container...")
        c.stop()
        c.remove()
docker_client.containers.run(image_name, name="devops-container", detach=True)
logging.info("Container deployed successfully.")

# 5. Monitor container
logging.info("Monitoring container for 10s...")
for _ in range(10):
    containers = docker_client.containers.list()
    for c in containers:
        logging.info(f"{c.name} | Status: {c.status}")
    time.sleep(1)