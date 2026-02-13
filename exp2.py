import os

directory_name = "my_data"
file_path = os.path.join(directory_name, "sample_data.txt")

os.makedirs(directory_name, exist_ok=True)

data = """Hello, World!
This is sample data written to a file.
"""

with open(file_path, 'w') as file:
    file.write(data)

print(f"Directory created: {directory_name}")
print(f"File created: {file_path}")
print(f"Data written successfully!")

with open(file_path, 'r') as file:
    content = file.read()
    print(f"\nFile contents:\n{content}")