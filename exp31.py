import os
import time
import logging
import subprocess
import docker
from git import Repo

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

project_path = r"C:/Users/Nihalika Raj Sharma/OneDrive/Desktop/THANKYOU/devops_lab/devopslab"

client = docker.from_env()
repo = Repo(project_path)

def pull_code():
    logging.info("Pulling latest code...")
    repo.remotes.origin.pull()

def build():
    logging.info("Building project...")
    time.sleep(2)
    logging.info("Build successful")

def test():
    logging.info("Running tests...")
    result = subprocess.run(["python", "-m", "unittest", "discover", "./tests"], capture_output=True, text=True)
    
    logging.info(result.stdout)
    return result.returncode == 0

def docker_build():
    logging.info("Building Docker image...")
    image, logs = client.images.build(path=project_path, tag="devops-app:latest")
    
    for log in logs:
        if 'stream' in log:
            logging.info(log['stream'].strip())

def deploy():
    logging.info("Deploying container...")
    client.containers.run("devops-app:latest", detach=True, name="devops-container", ports={'5000/tcp':5000})
    logging.info("Deployment successful")

def pipeline():
    logging.info("Pipeline started")

    pull_code()
    build()

    if not test():
        logging.error("Tests failed. Stopping pipeline.")
        return

    docker_build()
    deploy()

    logging.info("Pipeline completed successfully")

pipeline()