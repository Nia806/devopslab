import shutil
import os

def compress_directory(directory, output_filename):
    print(f"Compressing directory: {directory}")
    
    base_name = output_filename.replace('.zip', '')
    
    archive_path = shutil.make_archive(base_name, 'zip', directory)
    
    print(f"Compressed to: {archive_path}")
    print(f"Archive size: {os.path.getsize(archive_path)} bytes")
    
    return archive_path

def extract_archive(archive_path, extract_to):
    print(f"Extracting archive: {archive_path}")
    
    os.makedirs(extract_to, exist_ok=True)
    
    shutil.unpack_archive(archive_path, extract_to)
    
    print(f"Extracted to: {extract_to}")
    
    extracted_files = os.listdir(extract_to)
    print(f"Files extracted: {len(extracted_files)}")
    for file in extracted_files:
        print(f"  - {file}")

directory_to_compress = "my_data"
archive_name = "my_data_backup.zip"

compress_directory(directory_to_compress, archive_name)

print("\n" + "="*50 + "\n")

extract_to_path = "extracted_data"
extract_archive(archive_name, extract_to_path)