import os
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')

project_path = r"C:/Users/Nihalika Raj Sharma/OneDrive/Desktop/THANKYOU/devops_lab/devopslab"

infrastructure = {
    "app_server": {
        "dirs": ["app", "logs"],
        "files": {
            "app/config.txt": "PORT=5000\nDEBUG=True",
            "logs/app.log": ""
        }
    },
    "db_server": {
        "dirs": ["data"],
        "files": {
            "data/db.txt": "Database initialized"
        }
    }
}

for service, details in infrastructure.items():
    base_path = os.path.join(project_path, service)

    os.makedirs(base_path, exist_ok=True)
    logging.info(f"{service} created")

    for d in details["dirs"]:
        dir_path = os.path.join(base_path, d)
        os.makedirs(dir_path, exist_ok=True)
        logging.info(f"Directory created: {dir_path}")

    for file, content in details["files"].items():
        file_path = os.path.join(base_path, file)
        with open(file_path, "w") as f:
            f.write(content)
        logging.info(f"File created: {file_path}")