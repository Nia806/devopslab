import os
import time

def delete_old_files(directory, days):
    current_time = time.time()
    seconds_in_day = 86400
    threshold = days * seconds_in_day
    
    deleted_count = 0
    
    print(f"Searching for files older than {days} days in: {directory}\n")
    
    for filename in os.listdir(directory):
        file_path = os.path.join(directory, filename)
        
        if os.path.isfile(file_path):
            file_modified_time = os.path.getmtime(file_path)
            age = current_time - file_modified_time
            
            if age > threshold:
                os.remove(file_path)
                print(f"Deleted: {filename} (Age: {age / seconds_in_day:.2f} days)")
                deleted_count += 1
    
    print(f"\nTotal files deleted: {deleted_count}")

directory = "my_data"
days = 7
delete_old_files(directory, days)