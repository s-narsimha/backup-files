import os
import shutil
import sys
from datetime import datetime

def generate_unique_filename(destination_path):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    base, ext = os.path.splitext(destination_path)
    return f"{base}_{timestamp}{ext}"

def backup_files(source_dir, destination_dir):
    if not os.path.isdir(source_dir):
        print(f"Error: Source directory '{source_dir}' does not exist.")
        return

    if not os.path.isdir(destination_dir):
        print(f"Error: Destination directory '{destination_dir}' does not exist.")
        return

    items = os.listdir(source_dir)
    print(f"Found {len(items)} items in source directory.")

    for item in items:
        source_item = os.path.join(source_dir, item)

        if os.path.isdir(source_item):
            print(f"Found directory: {item}")

            destination_item = os.path.join(destination_dir, item)

            if os.path.exists(destination_item):
                print(f"Directory '{item}' exists in destination. Generating unique name...")
                destination_item = generate_unique_filename(destination_item)

            try:
                print(f"Copying directory {item} to {destination_item}...")
                shutil.copytree(source_item, destination_item)
                print(f"Successfully copied directory '{item}' to '{destination_item}'")
            except Exception as e:
                print(f"Error copying directory {item}: {e}")
        
        elif os.path.isfile(source_item):
            print(f"Found file: {item}")

            destination_item = os.path.join(destination_dir, item)

            if os.path.exists(destination_item):
                print(f"File '{item}' exists in destination. Generating unique name...")
                destination_item = generate_unique_filename(destination_item)

            try:
                print(f"Copying file {item} to {destination_item}...")
                shutil.copy(source_item, destination_item)
                print(f"Successfully copied file '{item}' to '{destination_item}'")
            except Exception as e:
                print(f"Error copying file {item}: {e}")

def main():
    if len(sys.argv) != 3:
        print("Usage: python backup.py <source_directory> <destination_directory>")
        sys.exit(1)
    
    source_dir = sys.argv[1]
    destination_dir = sys.argv[2]
    
    backup_files(source_dir, destination_dir)

if __name__ == "__main__":
    main()