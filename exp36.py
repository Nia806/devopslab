import docker
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

client = docker.from_env()

NEW_IMAGE = "devops-app:latest"
OLD_IMAGE = "devops-app:previous"

def deploy(image_name):
    try:
        logging.info(f"Deploying {image_name}...")
        
        container = client.containers.run(
            image_name,
            name="devops-container",
            detach=True
        )
        
        logging.info("Deployment successful")
        return True

    except Exception as e:
        logging.error(f"Deployment failed: {e}")
        return False

def rollback():
    logging.info("Rolling back to previous version...")
    
    try:
        old_container = client.containers.run(
            OLD_IMAGE,
            name="devops-container",
            detach=True
        )
        logging.info("Rollback successful")
    except Exception as e:
        logging.error(f"Rollback failed: {e}")

def stop_existing():
    containers = client.containers.list(all=True)
    for c in containers:
        if c.name == "devops-container":
            logging.info("Stopping existing container...")
            c.stop()
            c.remove()

def pipeline():
    stop_existing()

    if not deploy(NEW_IMAGE):
        rollback()

pipeline()