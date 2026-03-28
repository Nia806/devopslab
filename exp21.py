import logging
import time
import subprocess

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

def build():
    logging.info("Building project...")
    time.sleep(2)
    logging.info("Build successful")

def test():
    logging.info("Running tests...")
    result = subprocess.run(["python", "-m", "unittest", "discover"], capture_output=True, text=True)
    
    if result.returncode == 0:
        logging.info("All tests passed")
    else:
        logging.error("Tests failed")
        logging.error(result.stdout)

def deploy():
    logging.info("Deploying application...")
    time.sleep(2)
    logging.info("Deployment successful")

def ci_pipeline():
    logging.info("CI Pipeline started")

    build()
    test()
    deploy()

    logging.info("CI Pipeline completed")

ci_pipeline()