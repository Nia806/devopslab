import logging

log_file = "app.log"

errors = []

with open(log_file, "r") as f:
    for line in f:
        if "ERROR" in line or "FAILED" in line:
            errors.append(line.strip())

print("=== Error Report ===")

if not errors:
    print("No errors found")
else:
    for e in errors:
        print(e)