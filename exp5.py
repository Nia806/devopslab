import os
import time

def check_file_info(filename):
    if os.path.exists(filename):
        print(f"File exists: {filename}")
        
        file_size = os.path.getsize(filename)
        print(f"Size: {file_size} bytes")
        
        modified_time = os.path.getmtime(filename)
        readable_time = time.ctime(modified_time)
        print(f"Last Modified: {readable_time}")
    else:
        print(f"File does not exist: {filename}")

filename = "my_data/sample_data.txt"
check_file_info(filename)