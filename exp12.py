import os
import time
import hashlib
from datetime import datetime

def get_file_hash(filepath):
    hash_md5 = hashlib.md5()
    try:
        with open(filepath, "rb") as f:
            for chunk in iter(lambda: f.read(4096), b""):
                hash_md5.update(chunk)
        return hash_md5.hexdigest()
    except:
        return None

def log_change(log_file, message):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(log_file, 'a') as f:
        f.write(f"[{timestamp}] {message}\n")
    print(f"[{timestamp}] {message}")

def track_directory(directory, log_file, interval=5):
    file_hashes = {}
    
    log_change(log_file, f"Started tracking directory: {directory}")
    
    for filename in os.listdir(directory):
        filepath = os.path.join(directory, filename)
        if os.path.isfile(filepath):
            file_hashes[filepath] = get_file_hash(filepath)
    
    log_change(log_file, f"Initial scan complete. Tracking {len(file_hashes)} files")
    
    print(f"\nMonitoring '{directory}' for changes... (Press Ctrl+C to stop)\n")
    
    try:
        while True:
            time.sleep(interval)
            
            current_files = set()
            for filename in os.listdir(directory):
                filepath = os.path.join(directory, filename)
                if os.path.isfile(filepath):
                    current_files.add(filepath)
                    current_hash = get_file_hash(filepath)
                    
                    if filepath not in file_hashes:
                        size = os.path.getsize(filepath)
                        log_change(log_file, f"NEW FILE: {filename} (Size: {size} bytes)")
                        file_hashes[filepath] = current_hash
                    
                    elif file_hashes[filepath] != current_hash:
                        size = os.path.getsize(filepath)
                        mod_time = datetime.fromtimestamp(os.path.getmtime(filepath)).strftime('%Y-%m-%d %H:%M:%S')
                        log_change(log_file, f"MODIFIED: {filename} (Size: {size} bytes, Modified: {mod_time})")
                        file_hashes[filepath] = current_hash
            
            deleted_files = set(file_hashes.keys()) - current_files
            for filepath in deleted_files:
                filename = os.path.basename(filepath)
                log_change(log_file, f"DELETED: {filename}")
                del file_hashes[filepath]
    
    except KeyboardInterrupt:
        log_change(log_file, "Tracking stopped by user")
        print("\nTracking stopped")

directory_to_track = "tracked_folder"
log_file = "file_changes.log"

os.makedirs(directory_to_track, exist_ok=True)

with open(os.path.join(directory_to_track, "sample.txt"), "w") as f:
    f.write("Initial content")

track_directory(directory_to_track, log_file, interval=3)