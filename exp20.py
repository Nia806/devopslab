print("HELLO")
import os
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

project_path = r"C:/Users/Nihalika Raj Sharma/OneDrive/Desktop/THANKYOU/devops_lab/devopslab"

print("Starting validation...")

required_structure = [
    "src",
    "tests",
    "docker",
    ".github/workflows",
    "README.md",
    "requirements.txt"
]

for item in required_structure:
    full_path = os.path.join(project_path, item)
    
    if os.path.exists(full_path):
        logging.info(f"{item} exists")
    else:
        logging.warning(f"{item} is MISSING")

print("Validation complete.")