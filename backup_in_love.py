import os
import shutil
import datetime
from file import *

BACKUP_ROOT_DIR = "backups"

# List of all files used in the system
ALL_DATA_FILES = [
    FILE_SCHOOLS,
    FILE_DEPARTMENTS,
    FILE_MAJORS,
    FILE_TEACHERS,
    FILE_CLASSES,
    FILE_SUBJECTS,
    FILE_STUDENTS,
    FILE_SESSIONS
]

def create_backup():
    print("\n================== SYSTEM BACKUP ==================")
    
    # 1. Create unique folder name based on time
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    backup_folder = os.path.join(BACKUP_ROOT_DIR, f"backup_{timestamp}")

    # 2. Ensure backup root exists
    if not os.path.exists(BACKUP_ROOT_DIR):
        os.makedirs(BACKUP_ROOT_DIR)

    # 3. Create the specific backup folder
    os.makedirs(backup_folder)

    # 4. Copy files
    count = 0
    for file_path in ALL_DATA_FILES:
        if os.path.exists(file_path):
            try:
                shutil.copy(file_path, backup_folder)
                count += 1
            except Exception as e:
                print(f"⚠️ Could not backup {file_path}: {e}")
    
    if count > 0:
        print(f"✅ Success! {count} files backed up to:")
        print(f"   📂 {backup_folder}")
    else:
        print("⚠️ No data files found to backup.")
    
    go_back()

def restore_backup():
    print("\n================== RESTORE DATA ==================")
    
    if not os.path.exists(BACKUP_ROOT_DIR):
        print("❌ No backup folder found.")
        go_back()
        return

    # 1. List available backups
    backups = sorted(os.listdir(BACKUP_ROOT_DIR), reverse=True)
    valid_backups = [b for b in backups if os.path.isdir(os.path.join(BACKUP_ROOT_DIR, b))]

    if not valid_backups:
        print("❌ No backup history found.")
        go_back()
        return

    print("Available Backups:")
    for idx, folder_name in enumerate(valid_backups):
        print(f"{idx + 1}. {folder_name}")

    # 2. Select Backup
    choice = input("\nEnter number to restore (or '0' to cancel): ")
    
    if choice == '0':
        return

    try:
        selected_idx = int(choice) - 1
        if 0 <= selected_idx < len(valid_backups):
            selected_folder = valid_backups[selected_idx]
            source_path = os.path.join(BACKUP_ROOT_DIR, selected_folder)

            confirm = input(f"⚠️ DANGER: This will OVERWRITE current data with '{selected_folder}'.\nAre you sure? (yes/no): ")
            
            if confirm.lower() == "yes":
                # Restore files
                for filename in os.listdir(source_path):
                    full_file_name = os.path.join(source_path, filename)
                    if os.path.isfile(full_file_name):
                        shutil.copy(full_file_name, ".") # Copy back to current directory
                print("✅ System successfully restored!")
            else:
                print("Restore cancelled.")
        else:
            print("Invalid selection.")
    except ValueError:
        print("Invalid input.")

    go_back()

def go_back():
    input("\nPress [Enter] to go back...")
