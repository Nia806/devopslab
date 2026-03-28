import os
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

base_path = r"C:/Users/Nihalika Raj Sharma/OneDrive/Desktop/THANKYOU/devops_lab/devopslab/cloud"

infrastructure = {
    "web_server": ["app", "logs"],
    "db_server": ["data"],
    "load_balancer": ["config"]
}

for service, folders in infrastructure.items():
    service_path = os.path.join(base_path, service)
    os.makedirs(service_path, exist_ok=True)
    logging.info(f"{service} provisioned")

    for folder in folders:
        folder_path = os.path.join(service_path, folder)
        os.makedirs(folder_path, exist_ok=True)
        logging.info(f"Created: {folder_path}")

logging.info("Cloud infrastructure simulation complete")