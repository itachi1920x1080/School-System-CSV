import json
import os
import datetime
from file import *
from load import *

def take_attendance():
    print("\n================== TAKE ATTENDANCE ==================")
    
    # 1. Load Essential Data
    classes = load_classes()
    students = load_students()
    subjects = load_subjects()
    attendance_data = load_attendance()

    if not classes:
        print("❌ No classes found. Setup classes first.")
        return
    if not students:
        print("❌ No students found. Add students first.")
        return

    # ---------------------------------------------------------
    # STEP 1: SELECT CLASS
    # ---------------------------------------------------------
    print("\n--- Select Class ---")
    for cid, c in classes.items():
        c_name = c.get('class_name', c.get('name', 'Unknown'))
        print(f"ID: {cid} | Class: {c_name}")
    
    class_id = input("Enter Class ID: ").strip()
    if class_id not in classes:
        print("❌ Invalid Class ID.")
        return

    selected_class = classes[class_id]
    class_major_id = selected_class.get('major_id') # needed to find students

    # ---------------------------------------------------------
    # STEP 2: SELECT SUBJECT (Optional but Recommended)
    # ---------------------------------------------------------
    print("\n--- Select Subject ---")
    # Filter subjects by the same major if possible, or show all
    for sid, s in subjects.items():
        print(f"ID: {sid} | Subject: {s['subject_name']}")
    
    subject_id = input("Enter Subject ID: ").strip()
    if subject_id not in subjects:
        print("❌ Invalid Subject ID.")
        return
    
    subject_name = subjects[subject_id]['subject_name']

    # ---------------------------------------------------------
    # STEP 3: DATE SELECTION
    # ---------------------------------------------------------
    date_str = datetime.date.today().strftime("%Y-%m-%d")
    print(f"\nDate set to today: {date_str}")
    change_date = input("Change date? (y/n): ").lower()
    if change_date == 'y':
        date_str = input("Enter Date (YYYY-MM-DD): ").strip()

    # ---------------------------------------------------------
    # STEP 4: FIND STUDENTS
    # ---------------------------------------------------------
    # We filter students who belong to the same Major as the Class
    # (Assuming strict linking: Student Major == Class Major)
    class_students = {
        sid: s for sid, s in students.items() 
        if s.get('major_id') == class_major_id
    }

    if not class_students:
        print(f"❌ No students found for the Major ID linked to this class.")
        return

    print(f"\n📋 Taking attendance for {len(class_students)} students...")
    print("Instruction: Type 'p' (Present), 'a' (Absent), 'per' (Permission)")

    # ---------------------------------------------------------
    # STEP 5: RECORDING LOOP
    # ---------------------------------------------------------
    current_record = {}
    
    present_count = 0
    absent_count = 0
    
    for sid, s in class_students.items():
        while True:
            status = input(f"Student: {s['student_name']} (ID:{sid}) > ").strip().lower()
            
            if status in ['p', 'present', '']:
                final_status = "Present"
                present_count += 1
                break
            elif status in ['a', 'absent']:
                final_status = "Absent"
                absent_count += 1
                break
            elif status in ['per', 'permission']:
                final_status = "Permission"
                break
            else:
                print("⚠️ Invalid input. Use p, a, or per.")

        current_record[sid] = {
            "name": s['student_name'],
            "status": final_status
        }

    # ---------------------------------------------------------
    # STEP 6: SAVE TO FILE
    # ---------------------------------------------------------
    # Create a unique ID for this attendance session
    # Format: att_CLASSID_SUBJECTID_DATE
    record_id = f"att_{class_id}_{subject_id}_{date_str}"
    
    attendance_entry = {
        "date": date_str,
        "class_id": class_id,
        "class_name": selected_class.get('class_name', 'Unknown'),
        "subject_id": subject_id,
        "subject_name": subject_name,
        "total_present": present_count,
        "total_absent": absent_count,
        "details": current_record
    }

    attendance_data[record_id] = attendance_entry

    try:
        with open(FILE_ATTENDANCE, "w", encoding="utf-8") as f:
            json.dump(attendance_data, f, indent=4, ensure_ascii=False)
        print("\n✅ Attendance Saved Successfully!")
        print(f"   Summary: {present_count} Present, {absent_count} Absent.")
    except Exception as e:
        print(f"❌ Error saving attendance: {e}")