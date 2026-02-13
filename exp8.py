import os

def rename_multiple_files(directory, prefix="", suffix="", replace_from="", replace_to=""):
    print(f"Renaming files in: {directory}\n")
    
    files = [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]
    
    renamed_count = 0
    
    for filename in files:
        old_path = os.path.join(directory, filename)
        
        name, extension = os.path.splitext(filename)
        
        if replace_from and replace_to:
            new_name = name.replace(replace_from, replace_to)
        else:
            new_name = name
        
        new_filename = f"{prefix}{new_name}{suffix}{extension}"
        new_path = os.path.join(directory, new_filename)
        
        if old_path != new_path:
            os.rename(old_path, new_path)
            print(f"Renamed: {filename} -> {new_filename}")
            renamed_count += 1
    
    print(f"\nTotal files renamed: {renamed_count}")

directory = "my_data"
rename_multiple_files(directory, prefix="new_", suffix="_v1")