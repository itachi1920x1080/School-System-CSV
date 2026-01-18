import os
import json
from file import *
from load import *
from Next_id import *

def delete_school():
    print("\n================== DELETE SCHOOL =================")
    
    schools = load_date(FILE_SCHOOLS)

    if not schools:
        print("No schools found to delete.")
        return

    print("\nExisting Schools:")
    for sid, name in schools.items():
        print(f"ID: {sid} | Name: {name}")

    school_id = input("Enter School ID to delete: ").strip()

    if school_id in schools:
        deleted_name = schools.pop(school_id)
        
        try:
            with open(FILE_SCHOOLS, "w", encoding="utf-8") as f:
                json.dump(schools, f, indent=4, ensure_ascii=False)
            print(f"✅ School '{deleted_name}' (ID: {school_id}) has been deleted.")
        except Exception as e:
            print(f"❌ Error saving file: {e}")
    else:
        print("❌ Invalid School ID.")

def delete_department():
    print("\n======================DELETE DEPARTMENT =================")
    schools = load_date(FILE_SCHOOLS)
    departments=load_departments()

    if not schools:
        print("No Schools Found")
        return

    if not departments:
        print("No Departments Found")
        return

    print("\nSchools:")
    for school_id, school_name in schools.items():
        print(f"ID: {school_id} | School: {school_name}")

    try:
        school_id = int(input("Enter School ID: ").strip())
    except ValueError:
        print("School ID must be a number")
        return

    if str(school_id) not in schools:
        print("Invalid School ID")
        return

    print("\nDepartments:")
    filtered_departments = {
        dep_id: dep
        for dep_id, dep in departments.items()
        if dep["school_id"] == school_id
    }

    for dep_id, dep in filtered_departments.items():
        print(f"ID: {dep_id} | Name: {dep['name']}")

    dep_id = input("Enter Department ID to delete: ").strip()

    if dep_id in filtered_departments:
        deleted_dep = filtered_departments.pop(dep_id)

        try:
            with open(FILE_DEPARTMENTS, "w", encoding="utf-8") as f:
                json.dump(filtered_departments, f, indent=4, ensure_ascii=False)
            print(f"✅ Department '{deleted_dep['name']}' (ID: {dep_id}) has been deleted.")
        except Exception as e:
            print(f"❌ Error saving file: {e}")
    else:
        print("❌ Invalid Department ID.")



def  delete_major():
    print("\n======================DELETE MAJOR =================")
    majors = load_majors()

    if not majors:
        print("No Majors Found")
        return

    print("\nMajors:")
    for major_id, major in majors.items():
        print(f"ID: {major_id} | Name: {major['name']}")

    major_id = input("Enter Major ID to delete: ").strip()

    if major_id in majors:
        deleted_major = majors.pop(major_id)

        try:
            with open(FILE_MAJORS, "w", encoding="utf-8") as f:
                json.dump(majors, f, indent=4, ensure_ascii=False)
            print(f"✅ Major '{deleted_major['name']}' (ID: {major_id}) has been deleted.")
        except Exception as e:
            print(f"❌ Error saving file: {e}")
    else:
        print("❌ Invalid Major ID.")
    

def delete_teacher():
    print("\n======================DELETE TEACHER =================")
    teachers = load_teachers()

    if not teachers:
        print("No Teachers Found")
        return

    print("\nTeachers:")
    for teacher_id, teacher in teachers.items():
        print(f"ID: {teacher_id} | Name: {teacher['name']}")

    teacher_id = input("Enter Teacher ID to delete: ").strip()

    if teacher_id in teachers:
        deleted_teacher = teachers.pop(teacher_id)

        try:
            with open(FILE_TEACHERS, "w", encoding="utf-8") as f:
                json.dump(teachers, f, indent=4, ensure_ascii=False)
            print(f"✅ Teacher '{deleted_teacher['name']}' (ID: {teacher_id}) has been deleted.")
        except Exception as e:
            print(f"❌ Error saving file: {e}")
    else:
        print("❌ Invalid Teacher ID.")



def delete_class(target_id=None):
    # If called without an ID, print the header (User interaction mode)
    if target_id is None:
        print("\n====================== DELETE CLASS =================")
    
    classes = load_classes()

    if not classes:
        if target_id is None: print("No Classes Found")
        return

    # If no ID provided, show list and ask user
    if target_id is None:
        print("\nClasses:")
        for class_id, class_info in classes.items():
            # Check key name (your code used 'name' but load might return 'class_name')
            c_name = class_info.get('class_name', class_info.get('name', 'Unknown'))
            print(f"ID: {class_id} | Name: {c_name}")

        target_id = input("Enter Class ID to delete: ").strip()

    # Perform Deletion
    if target_id in classes:
        deleted_class = classes.pop(target_id)
        c_name = deleted_class.get('class_name', deleted_class.get('name', 'Unknown'))

        try:
            with open(FILE_CLASSES, "w", encoding="utf-8") as f:
                json.dump(classes, f, indent=4, ensure_ascii=False)
            print(f"✅ Class '{c_name}' (ID: {target_id}) has been deleted.")
        except Exception as e:
            print(f"❌ Error saving file: {e}")
    else:
        print(f"❌ Invalid Class ID: {target_id}")



def delete_all_classes():
    confirm = input("Are you sure you want to delete ALL classes? (y/n): ")
    if confirm.lower() == 'y':
        try:
            with open(FILE_CLASSES, "w", encoding="utf-8") as f:
                json.dump({}, f, indent=4) # Write empty JSON object
            print("✅ All classes have been deleted.")
        except Exception as e:
            print(f"❌ Error clearing file: {e}")
    else:
        print("Operation cancelled.")


# def delete_student():
#     print("\n======================DELETE STUDENT =================")
#     schools =load_date(FILE_SCHOOLS)
#     departments=load_departments()
#     majors = load_majors()
#     students=load_students()

#     if not students:
#         print("No Students Found")
#         return
#     print("\nSchools:")


def delete_student():
    print("\n====================== DELETE STUDENT =================")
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

    # --- 3. Delete ---
    student_id = input("\nEnter Student ID to delete: ").strip()

    if student_id in students:
        deleted_name = students.pop(student_id)['student_name']
        try:
            with open(FILE_STUDENTS, "w", encoding="utf-8") as f:
                json.dump(students, f, indent=4, ensure_ascii=False)
            print(f"✅ Student '{deleted_name}' (ID: {student_id}) has been deleted.")
        except Exception as e:
            print(f"❌ Error saving file: {e}")
    else:
        print("❌ Invalid Student ID.")

        