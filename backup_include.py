import os
import shutil
import datetime
from file import *

# Backup storage location
BACKUP_ROOT_DIR = "backups"

# ==========================================
# 1. HELPER: DETECT FILES
# ==========================================
def get_all_data_files():
    """
    Automatically finds all file paths defined in file.py 
    that start with 'FILE_'.
    """
    import file
    data_files = []
    
    # Loop through everything in file.py
    for var_name in dir(file):
        # We only want variables like FILE_SCHOOLS, FILE_STUDENTS, etc.
        if var_name.startswith("FILE_") and var_name != "FILE_FOLDER":
            file_path = getattr(file, var_name)
            # Only add if it's a string (file path)
            if isinstance(file_path, str):
                data_files.append(file_path)
                
    return data_files

# ==========================================
# 2. CREATE BACKUP
# ==========================================
def create_backup():
    print("\n================== 💾 SYSTEM BACKUP ==================")
    
    # 1. Create a timestamped folder
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    backup_folder = os.path.join(BACKUP_ROOT_DIR, f"backup_{timestamp}")

    if not os.path.exists(backup_folder):
        try:
            os.makedirs(backup_folder)
        except OSError as e:
            print(f"❌ Error creating folder: {e}")
            go_back()
            return

    # 2. Find files to copy
    files_to_copy = get_all_data_files()
    count = 0

    print(f"Backing up to: {backup_folder} ...\n")

    for file_path in files_to_copy:
        if os.path.exists(file_path):
            try:
                shutil.copy2(file_path, backup_folder)
                filename = os.path.basename(file_path)
                print(f"   ✅ Saved: {filename}")
                count += 1
            except Exception as e:
                print(f"   ⚠️ Failed: {file_path} ({e})")
    
    if count == 0:
        print("\n⚠️ No data files found to backup.")
    else:
        print(f"\n🎉 Success! {count} files backed up.")
    
    go_back()

# ==========================================
# 3. RESTORE BACKUP
# ==========================================
def restore_backup():
    print("\n================== ♻️ RESTORE DATA ==================")
    
    if not os.path.exists(BACKUP_ROOT_DIR):
        print("❌ No backup history found.")
        go_back()
        return

    # 1. List available backups
    backups = sorted(os.listdir(BACKUP_ROOT_DIR), reverse=True)
    valid_backups = [b for b in backups if os.path.isdir(os.path.join(BACKUP_ROOT_DIR, b))]

    if not valid_backups:
        print("❌ No valid backup folders found.")
        go_back()
        return

    print("Available Restore Points:")
    for i, folder in enumerate(valid_backups):
        print(f"{i + 1}. {folder}")

    # 2. Select a backup
    choice = input("\nEnter number to restore (or '0' to cancel): ").strip()
    
    if choice == '0':
        return

    try:
        idx = int(choice) - 1
        if 0 <= idx < len(valid_backups):
            selected_folder = valid_backups[idx]
            source_path = os.path.join(BACKUP_ROOT_DIR, selected_folder)
            
            print(f"\n⚠️ WARNING: This will OVERWRITE your current data with '{selected_folder}'.")
            confirm = input("❓ Are you sure? (yes/no): ").lower()
            
            if confirm == "yes":
                # Copy files back to the main data folder
                files = os.listdir(source_path)
                restored_count = 0
                
                # Determine destination (FILE_FOLDER from file.py)
                import file
                dest_folder = getattr(file, "FILE_FOLDER", ".")

                for filename in files:
                    full_src_path = os.path.join(source_path, filename)
                    if os.path.isfile(full_src_path):
                        shutil.copy2(full_src_path, dest_folder)
                        restored_count += 1
                
                print(f"\n✅ System Restored! {restored_count} files recovered.")
            else:
                print("Restore cancelled.")
        else:
            print("❌ Invalid selection.")
    except ValueError:
        print("❌ Input must be a number.")
        
    go_back()

# ==========================================
# 4. UTILITY: GO BACK
# ==========================================
def go_back():
    """Pauses the screen until user presses Enter."""
    input("\nPress [Enter] to go back...")