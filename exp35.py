import os
import re

repo_path = r"C:/Users/Nihalika Raj Sharma/OneDrive/Desktop/THANKYOU/devops_lab/devopslab"

patterns = {
    "API_KEY": r"api[_-]?key\s*=\s*['\"][A-Za-z0-9]{8,}['\"]",
    "PASSWORD": r"password\s*=\s*['\"].+['\"]",
    "SECRET": r"secret\s*=\s*['\"].+['\"]",
    "TOKEN": r"token\s*=\s*['\"].+['\"]"
}

found = False

print("=== Security Scan Report ===")

for root, dirs, files in os.walk(repo_path):
    for file in files:
        if file.endswith((".py", ".txt", ".env", ".json")):
            path = os.path.join(root, file)
            
            with open(path, "r", errors="ignore") as f:
                content = f.read()
                
                for key, pattern in patterns.items():
                    matches = re.findall(pattern, content, re.IGNORECASE)
                    if matches:
                        found = True
                        print(f"\n[{key}] found in {file}:")
                        for m in matches:
                            print(m)

if not found:
    print("No secrets detected")