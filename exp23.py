import logging
import subprocess
import sys
import time

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

def build():
    logging.info("Building project...")
    time.sleep(2)
    return True

def test():
    logging.info("Running tests...")
    result = subprocess.run([sys.executable, "-m", "unittest", "discover", "./tests"], capture_output=True, text=True)
    
    logging.info(result.stdout)
    
    return result.returncode == 0

def deploy():
    logging.info("Deploying to production...")
    time.sleep(2)
    logging.info("Deployment successful")

def cd_pipeline():
    logging.info("CD Pipeline started")

    if not build():
        logging.error("Build failed")
        return

    if not test():
        logging.error("Tests failed. Deployment stopped")
        return

    deploy()
    logging.info("CD Pipeline completed")

cd_pipeline()