import os

project_path = r"C:/Users/Nihalika Raj Sharma/OneDrive/Desktop/THANKYOU/devops_lab/devopslab"

env_content = """ENV=development
DEBUG=True
PORT=5000
DB_URL=sqlite:///app.db
SECRET_KEY=your_secret_key
"""

config_json = """{
    "env": "development",
    "debug": true,
    "port": 5000,
    "database": "sqlite:///app.db"
}
"""

with open(os.path.join(project_path, ".env"), "w") as f:
    f.write(env_content)

with open(os.path.join(project_path, "config.json"), "w") as f:
    f.write(config_json)

print("Configuration files generated successfully")