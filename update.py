import json
import os
from file import *
from load import *

def update_school():
    print("\n================== UPDATE SCHOOL =================")
    
    schools = load_date(FILE_SCHOOLS) 

    if not schools:
        print("No schools found to update.")
        return

    print("\nExisting Schools:")
    for sid, name in schools.items():
        print(f"ID: {sid} | Name: {name}")

    school_id = input("Enter School ID to update: ").strip()
    
    if school_id not in schools:
        print("❌ Invalid School ID.")
        return

    current_name = schools[school_id]
    print(f"Current Name: {current_name}")
    
    new_name = input("Enter New School Name: ").strip()
    
    if not new_name:
        print("❌ Name cannot be empty.")
        return

    schools[school_id] = new_name

    try:
        with open(FILE_SCHOOLS, "w", encoding="utf-8") as f:
            json.dump(schools, f, indent=4, ensure_ascii=False)
        print(f"✅ School ID {school_id} updated from '{current_name}' to '{new_name}'.")
    except Exception as e:
        print(f"❌ Error saving file: {e}")

def update_department():
    print("\n====================== UPDATE DEPARTMENT =================")
    schools = load_date(FILE_SCHOOLS)
    departments = load_departments()

    if not departments:
        print("No Departments Found")
        return

    # --- Select School (Optional, but helps filter) ---
    print("\nSchools:")
    for sid, sname in schools.items():
        print(f"ID: {sid} | Name: {sname}")
        
    try:
        school_id = int(input("Enter School ID to filter (or 0 to skip): "))
    except:
        school_id = 0

    # --- Display Departments ---
    print("\nDepartments:")
    for dep_id, dep in departments.items():
        # Show if it matches school OR if user skipped filter (0)
        if school_id == 0 or dep["school_id"] == school_id:
            s_name = schools.get(str(dep["school_id"]), "Unknown")
            print(f"ID: {dep_id} | Name: {dep['name']} (School: {s_name})")

    # --- Update ---
    dep_id = input("Enter Department ID to update: ").strip()

    if dep_id not in departments:
        print("❌ Invalid Department ID")
        return

    print(f"Current Name: {departments[dep_id]['name']}")
    new_name = input("Enter New Department Name: ").strip()

    if not new_name:
        print("❌ Name cannot be empty")
        return

    # Update
    departments[dep_id]["name"] = new_name

    # Save
    with open(FILE_DEPARTMENTS, "w", encoding="utf-8") as f:
        json.dump(departments, f, indent=4, ensure_ascii=False)
    
    print(f"✅ Department updated to '{new_name}'")



def update_major():
    print("\n====================== UPDATE MAJOR =================")
    schools = load_date(FILE_SCHOOLS)
    departments = load_departments()
    majors = load_majors()

    if not majors:
        print("No Majors Found")
        return

    print("\nSchools:")
    for sid, sname in schools.items():
        print(f"ID: {sid} | Name: {sname}")
    
    try:
        school_id = int(input("Enter School ID (or 0 to list all): "))
    except ValueError:
        school_id = 0

    if school_id != 0:
        print("\nDepartments:")
        filtered_deps = {k: v for k, v in departments.items() if v["school_id"] == school_id}
        for did, d in filtered_deps.items():
            print(f"ID: {did} | Name: {d['name']}")
        
        try:
            dep_id = int(input("Enter Dept ID (or 0 for all in school): "))
        except ValueError:
            dep_id = 0
    else:
        dep_id = 0

    print("\nMajors:")
    found = False
    for mid, m in majors.items():

        match_school = (school_id == 0) or (m["school_id"] == school_id)
        match_dep = (dep_id == 0) or (m["dep_id"] == dep_id)
        
        if match_school and match_dep:
            print(f"ID: {mid} | Name: {m['name']}")
            found = True
    
    if not found:
        print("No majors found for this selection.")
        return

    major_id = input("Enter Major ID to update: ").strip()

    if major_id not in majors:
        print("❌ Invalid Major ID")
        return

    print(f"Current Name: {majors[major_id]['name']}")
    new_name = input("Enter New Major Name: ").strip()

    if not new_name:
        print("❌ Name cannot be empty")
        return

    majors[major_id]["name"] = new_name

    try:
        with open(FILE_MAJORS, "w", encoding="utf-8") as f:
            json.dump(majors, f, indent=4, ensure_ascii=False)
        print(f"✅ Major updated to '{new_name}'")
    except Exception as e:
        print(f"❌ Error saving file: {e}")


def update_teacher():
    print("\n======================UPDATE TEACHER =================")
    teachers = load_teachers()

    if not teachers:
        print("No Teachers Found")
        return

    print("\nTeachers:")
    for teacher_id, teacher in teachers.items():
        print(f"ID: {teacher_id} | Name: {teacher['name']}")

    teacher_id = input("Enter Teacher ID to update: ").strip()

    if teacher_id not in teachers:
        print("❌ Invalid Teacher ID")
        return

    print(f"Current Name: {teachers[teacher_id]['name']}")
    new_name = input("Enter New Teacher Name: ").strip()

    if not new_name:
        print("❌ Name cannot be empty")
        return

    teachers[teacher_id]["name"] = new_name

    try:
        with open(FILE_TEACHERS, "w", encoding="utf-8") as f:
            json.dump(teachers, f, indent=4, ensure_ascii=False)
        print(f"✅ Teacher updated to '{new_name}'")
    except Exception as e:
        print(f"❌ Error saving file: {e}")


def update_class():
    print("\n====================== UPDATE CLASS =================")
    classes = load_classes()

    if not classes:
        print("No Classes Found")
        return

    # --- Display Classes ---
    print(f"{'ID':<5} | {'Class Name':<20} | {'School ID'}")
    print("-" * 40)
    for cid, c in classes.items():
        # Handle cases where key might be 'class_name' or 'name'
        c_name = c.get('class_name', c.get('name', 'Unknown'))
        print(f"{cid:<5} | {c_name:<20} | {c.get('school_id', 'N/A')}")

    # --- Select Class ---
    class_id = input("\nEnter Class ID to update: ").strip()

    if class_id not in classes:
        print("❌ Invalid Class ID")
        return

    current_name = classes[class_id].get('class_name', classes[class_id].get('name', 'Unknown'))
    print(f"Current Name: {current_name}")

    # --- Get New Data ---
    # Option 1: Type a custom name
    new_name = input("Enter New Class Name (leave empty to keep current): ").strip()

    if new_name:
        # Update the dictionary
        # We enforce 'class_name' key consistency here
        classes[class_id]['class_name'] = new_name
        # If old 'name' key existed, remove it to clean up data
        if 'name' in classes[class_id]:
            del classes[class_id]['name']

        # Save to JSON
        try:
            with open(FILE_CLASSES, "w", encoding="utf-8") as f:
                json.dump(classes, f, indent=4, ensure_ascii=False)
            print(f"✅ Class updated to '{new_name}'")
        except Exception as e:
            print(f"❌ Error saving file: {e}")
    else:
        print("No changes made.")
def update_student():
    print("\n====================== UPDATE STUDENT =================")
    schools = load_date(FILE_SCHOOLS)
    departments = load_departments()
    majors = load_majors()
    students = load_students()

    if not students:
        print("No Students Found")
        return

    # --- 1. Filter Logic (Optional) ---
    print("\nDo you want to filter students by Major? (y/n)")
    filter_choice = input("Enter choice: ").lower()

    filtered_students = students

    if filter_choice == 'y':
        # Select School
        print("\nSchools:")
        for sid, sname in schools.items():
            print(f"{sid}: {sname}")
        try:
            school_id = int(input("Enter School ID: "))
        except:
            school_id = 0

        # Select Department
        print("\nDepartments:")
        for did, d in departments.items():
            if d["school_id"] == school_id:
                print(f"{did}: {d['name']}")
        try:
            dep_id = int(input("Enter Dept ID: "))
        except:
            dep_id = 0

        # Select Major
        print("\nMajors:")
        for mid, m in majors.items():
            if m["dep_id"] == dep_id:
                print(f"{mid}: {m['name']}")
        try:
            major_id = int(input("Enter Major ID: "))
        except:
            major_id = 0

        # Apply Filter
        filtered_students = {
            sid: s for sid, s in students.items() 
            if s.get("major_id") == major_id
        }

        if not filtered_students:
            print("No students found in this major.")
            return

    # --- 2. Display List ---
    print("\nStudents List:")
    print(f"{'ID':<5} | {'Name'}")
    print("-" * 30)
    for sid, s in filtered_students.items():
        print(f"{sid:<5} | {s['student_name']}")

    student_id = input("\nEnter Student ID to Update: ").strip()
    
    if student_id not in students:
        print("❌ Invalid Student ID")
        return

    current_name = students[student_id]['student_name']
    print(f"Current Name: {current_name}")

    new_name = input("Enter New Student Name: ").strip()

    if not new_name:
        print("❌ Name cannot be empty. Update cancelled.")
        return

    students[student_id]['student_name'] = new_name 

    try:
        with open(FILE_STUDENTS, "w", encoding="utf-8") as f:
            json.dump(students, f, indent=4, ensure_ascii=False)
        print(f"✅ Student updated successfully from '{current_name}' to '{new_name}'!")
    except Exception as e:
        print(f"❌ Error saving file: {e}")