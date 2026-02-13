import os

def list_files_and_directories(path):
    print(f"Contents of: {path}\n")
    
    items = os.listdir(path)
    
    print("Directories:")
    for item in items:
        full_path = os.path.join(path, item)
        if os.path.isdir(full_path):
            print(f"  [DIR]  {item}")
    
    print("\nFiles:")
    for item in items:
        full_path = os.path.join(path, item)
        if os.path.isfile(full_path):
            print(f"  [FILE] {item}")

path = r"C:\Users\Nihalika Raj Sharma\OneDrive\Desktop\THANKYOU\devops_lab\devopslab"
list_files_and_directories(path)