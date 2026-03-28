import time
import logging
from git import Repo

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

repo = Repo(".")
last_commit = repo.head.commit.hexsha

while True:
    repo.remotes.origin.pull()
    current_commit = repo.head.commit.hexsha

    if current_commit != last_commit:
        logging.info("Change detected in repository")
        logging.info(f"Old Commit: {last_commit}")
        logging.info(f"New Commit: {current_commit}")
        logging.info("Triggering action...")
        last_commit = current_commit

    time.sleep(10)