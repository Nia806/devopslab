import os
import docker
import unittest
import logging
from datetime import datetime

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

# Paths and variables
repo_path = r"C:/Users/Nihalika Raj Sharma/OneDrive/Desktop/THANKYOU/devops_lab/devopslab"
report_file = os.path.join(repo_path, "devops_report.txt")
client = docker.from_env()

# Collect test results
loader = unittest.TestLoader()
suite = loader.discover(os.path.join(repo_path, "tests"))
runner = unittest.TextTestRunner(resultclass=unittest.TextTestResult)
result = runner.run(suite)

# Collect running containers
containers = client.containers.list(all=True)

# Generate report
with open(report_file, "w") as f:
    f.write(f"=== DevOps Report: {datetime.now()} ===\n\n")
    f.write("--- TEST RESULTS ---\n")
    f.write(f"Total: {result.testsRun}\n")
    f.write(f"Failures: {len(result.failures)}\n")
    f.write(f"Errors: {len(result.errors)}\n\n")
    
    f.write("--- RUNNING CONTAINERS ---\n")
    if not containers:
        f.write("No containers running\n")
    else:
        for c in containers:
            f.write(f"Name: {c.name} | Status: {c.status} | ID: {c.short_id}\n")

    f.write("\nReport generated successfully.\n")

logging.info(f"DevOps report created at {report_file}")