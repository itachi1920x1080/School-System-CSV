import csv
from load import *
from file import *
from backup_in_love import go_back

def export_students_to_csv():
    print("\n================== EXPORT STUDENTS ==================")
    students = load_students()
    
    if not students:
        print("No data to export.")
        return

    filename = "student_list_export.csv"
    
    try:
        with open(filename, mode='w', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            # Write Header
            writer.writerow(["ID", "Name", "Major ID", "School ID"])
            
            # Write Rows
            for sid, s in students.items():
                writer.writerow([sid, s['student_name'], s.get('major_id'), s.get('school_id')])
                
        print(f"✅ Successfully exported to '{filename}'")
        print("   You can open this file in Excel.")
    except Exception as e:
        print(f"❌ Export failed: {e}")
    
    go_back()