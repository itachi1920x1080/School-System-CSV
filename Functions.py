import os
import sys
import datetime
import time
import json
from file import *
from load import *
from Next_id import*
from backup_in_love import go_back


def add_school():
    schools = load_date(FILE_SCHOOLS) if os.path.exists(FILE_SCHOOLS) else {}

    print("\n================== ADD SCHOOL =================")
    school_name = input("Enter School Name: ")
    
    if not school_name:
        print("School name cannot be empty.")
        return

    new_id = generate_new_id(schools)

    schools[new_id] = school_name 
    
    # Save to JSON
    with open(FILE_SCHOOLS, "w", encoding="utf-8") as f:
        json.dump(schools, f, indent=4, ensure_ascii=False)
        
    print(f"✅ School '{school_name}' added successfully with ID {new_id}!")
    return new_id


def add_department():
    schools = load_date(FILE_SCHOOLS)
    departments = load_departments()

    print("\n====================== ADD DEPARTMENT =================")

    if not schools:
        print("No Schools Found")
        return

    # Select School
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

    # Input Department Name
    department_name = input("Enter Department Name: ").strip()
    if not department_name:
        print("Department name cannot be empty")
        return

    # Generate ID
    new_id = generate_new_id(departments)

    # Create Object
    departments[new_id] = {
        "school_id": school_id,
        "name": department_name
    }

    # Save to JSON
    with open(FILE_DEPARTMENTS, "w", encoding="utf-8") as f:
        json.dump(departments, f, indent=4, ensure_ascii=False)

    print(f"✅ Department '{department_name}' added successfully!")


def add_major():
    schools = load_date(FILE_SCHOOLS)
    departments = load_departments()
    majors = load_majors() # Ensure this loads JSON

    print("\n====================== ADD MAJOR =================")

    if not schools or not departments:
        print("No Schools or Departments Found")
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

    if not filtered_departments:
        print("No departments found for this school")
        return

    for dep_id, dep in filtered_departments.items():
        print(f"ID: {dep_id} | Name: {dep['name']}")

    try:
        dep_id = int(input("Enter Department ID: ").strip())
    except ValueError:
        print("Department ID must be a number")
        return

    if str(dep_id) not in filtered_departments:
        print("Invalid Department ID")
        return

    # 3. Input Major Name
    major_name = input("Enter Major Name: ").strip()
    if not major_name:
        print("Major name cannot be empty")
        return

    # 4. Save
    new_id = generate_new_id(majors)

    majors[new_id] = {
        "school_id": school_id,
        "dep_id": dep_id,
        "name": major_name
    }

    with open(FILE_MAJORS, "w", encoding="utf-8") as f:
        json.dump(majors, f, indent=4, ensure_ascii=False)

    print(f"✅ Major '{major_name}' added successfully!")
    return new_id


def add_teacher():
    schools = load_date(FILE_SCHOOLS)
    departments = load_departments()
    majors = load_majors()
    teachers = load_teachers() # You need to ensure load_teachers() reads JSON

    print("\n====================== ADD TEACHER =================")

    if not schools or not departments:
        print("No Schools or Departments Found")
        return

    # 1. Select School
    print("\nSchools:")
    for school_id, school_name in schools.items():
        print(f"ID: {school_id} | Name: {school_name}")

    try:
        school_id = int(input("Enter School ID: ").strip())
    except ValueError:
        print("School ID must be a number")
        return

    if str(school_id) not in schools:
        print("Invalid School ID")
        return

    # 2. Select Department
    print("\nDepartments:")
    filtered_departments = {
        dep_id: dep
        for dep_id, dep in departments.items()
        if dep["school_id"] == school_id
    }

    if not filtered_departments:
        print("No departments found for this school")
        return

    for dep_id, dep in filtered_departments.items():
        print(f"ID: {dep_id} | Name: {dep['name']}")

    try:
        dep_id = int(input("Enter Department ID: ").strip())
    except ValueError:
        print("Department ID must be a number")
        return

    if str(dep_id) not in filtered_departments:
        print("Invalid Department ID")
        return
    
    # 3. Select Major
    print("\nMajors:")
    filtered_majors = {
        major_id: major
        for major_id, major in majors.items()
        if major["dep_id"] == dep_id
    }

    if not filtered_majors:
        print("No majors found for this department")
        return

    for major_id, major in filtered_majors.items():
        print(f"ID: {major_id} | Name: {major['name']}")

    try:
        major_id = int(input("Enter Major ID: ").strip())
    except ValueError:
        print("Major ID must be a number")
        return

    if str(major_id) not in filtered_majors:
        print("Invalid Major ID")
        return
    
    # 4. Input Teacher Name
    teacher_name = input("Enter Teacher Name: ").strip()
    if not teacher_name:
        print("Teacher name cannot be empty")
        return

    # 5. Save
    new_id = generate_new_id(teachers)

    teachers[new_id] = {
        "school_id": school_id,
        "dep_id": dep_id,
        "major_id": major_id,
        "name": teacher_name
    }

    with open(FILE_TEACHERS, "w", encoding="utf-8") as f:
        json.dump(teachers, f, indent=4, ensure_ascii=False)

    print(f"✅ Teacher '{teacher_name}' added successfully!")
    return new_id


def add_class(auto_class_id=None, school_id=None, dep_id=None, major_id=None):
    schools = load_date(FILE_SCHOOLS)
    departments = load_departments()
    majors = load_majors()
    classes = load_classes()

    print("\n====================== ADD CLASS =================")

    # -------- School --------
    if school_id is None:
        print("\nSchools:")
        for sid, sname in schools.items():
            print(f"ID: {sid} | Name: {sname}")
        try:
            school_id = int(input("Enter School ID: "))
        except ValueError:
            print("School ID must be a number")
            return

    if str(school_id) not in schools:
        print("Invalid School ID")
        return

    # -------- Department --------
    if dep_id is None:
        filtered_departments = {did: d for did, d in departments.items() if d["school_id"] == school_id}
        print("\nDepartments:")
        for did, d in filtered_departments.items():
            print(f"ID: {did} | Name: {d['name']}")
        try:
            dep_id = int(input("Enter Department ID: "))
        except ValueError:
            print("Department ID must be a number")
            return
        if str(dep_id) not in filtered_departments:
            print("Invalid Department ID")
            return

    # -------- Major --------
    if major_id is None:
        filtered_majors = {mid: m for mid, m in majors.items() if m["dep_id"] == dep_id}
        print("\nMajors:")
        for mid, m in filtered_majors.items():
            print(f"ID: {mid} | Name: {m['name']}")
        try:
            major_id = int(input("Enter Major ID: "))
        except ValueError:
            print("Major ID must be a number")
            return
        if str(major_id) not in filtered_majors:
            print("Invalid Major ID")
            return

    # -------- Class --------
    if auto_class_id is None:
        print("\nAvailable Classes:")
        for cid, cname in CLASSES.items():
            print(f"{cid}: {cname}")
        try:
            class_id = int(input("Choose Class ID: "))
        except ValueError:
            print("Class ID must be a number")
            return
        if class_id not in CLASSES:
            print("Invalid Class ID")
            return
    else:
        class_id = auto_class_id
        print(f"Automatically adding class: {CLASSES[class_id]}")

    # -------- Save --------
    new_id = generate_new_id(classes)
    
    classes[new_id] = {
        "school_id": school_id,
        "dep_id": dep_id,
        "major_id": major_id,
        "class_name": CLASSES[class_id]
    }

    with open(FILE_CLASSES, "w", encoding="utf-8") as f:
        json.dump(classes, f, indent=4, ensure_ascii=False)

    print(f"✅ Class '{CLASSES[class_id]}' added successfully!")


def add_subject(school_id=None, dep_id=None, major_id=None):
    schools = load_date(FILE_SCHOOLS)
    departments = load_departments()
    majors = load_majors()
    subjects = load_subjects()  # Make sure this returns a dict
    print("\n====================== ADD SUBJECT =================")
    
    # -------- School --------
    if school_id is None:
        print("\nSchools:")
        for sid, sname in schools.items():
            print(f"ID: {sid} | Name: {sname}")
        try:
            school_id = int(input("Enter School ID: "))
        except ValueError:
            print("School ID must be a number")
            return

    if str(school_id) not in schools:
        print("Invalid School ID")
        return

    # -------- Department --------
    if dep_id is None:
        filtered_departments = {did: d for did, d in departments.items() if d["school_id"] == school_id}
        print("\nDepartments:")
        for did, d in filtered_departments.items():
            print(f"ID: {did} | Name: {d['name']}")
        try:
            dep_id = int(input("Enter Department ID: "))
        except ValueError:
            print("Department ID must be a number")
            return
        if str(dep_id) not in filtered_departments:
            print("Invalid Department ID")
            return

    # -------- Major --------
    if major_id is None:
        filtered_majors = {mid: m for mid, m in majors.items() if m["dep_id"] == dep_id}
        print("\nMajors:")
        for mid, m in filtered_majors.items():
            print(f"ID: {mid} | Name: {m['name']}")
        try:
            major_id = int(input("Enter Major ID: "))
        except ValueError:
            print("Major ID must be a number")
            return
        if str(major_id) not in filtered_majors:
            print("Invalid Major ID")
            return
        
    # -------- Subject Name --------
    name = input("Enter Subject Name: ").strip()
    if not name:
        print("Subject name cannot be empty")
        return

    # -------- Year Selection --------
    print("\nSelect Year:")
    for y_id, y_name in YEARS.items():
        print(f"{y_id}: {y_name}")
    try:
        year = int(input("Enter Year (1-4): "))
    except ValueError:
        print("Year must be a number")
        return
    if year not in YEARS:
        print("Invalid Year")
        return

    # -------- Generate New ID --------
    new_id = generate_new_id(subjects)

    # -------- Add Subject --------
    subjects[new_id] = {
        "school_id": school_id,
        "dep_id": dep_id,
        "major_id": major_id,
        "subject_name": name,
        "year": year,
        "year_name": YEARS[year]
    }

    with open(FILE_SUBJECTS, "w", encoding="utf-8") as f:
        json.dump(subjects, f, indent=4, ensure_ascii=False)

    print(f"✅ Subject '{name}' added successfully for {YEARS[year]}!")

    return  new_id

    

def add_student(student_id=None,school_id=None, dep_id=None, major_id=None):
    schools = load_date(FILE_SCHOOLS)
    departments = load_departments()
    majors = load_majors()
    student = load_students()
    
    print("\n====================== ADD STUDENT =================")
    # -------- School --------
    if school_id is None:
        print("\nSchools:")
        for sid, sname in schools.items():
            print(f"ID: {sid} | Name: {sname}")
        try:
            school_id = int(input("Enter School ID: "))
        except ValueError:
            print("School ID must be a number")
            return

    if str(school_id) not in schools:
        print("Invalid School ID")
        return

    # -------- Department --------
    if dep_id is None:
        filtered_departments = {did: d for did, d in departments.items() if d["school_id"] == school_id}
        print("\nDepartments:")
        for did, d in filtered_departments.items():
            print(f"ID: {did} | Name: {d['name']}")
        try:
            dep_id = int(input("Enter Department ID: "))
        except ValueError:
            print("Department ID must be a number")
            return
        if str(dep_id) not in filtered_departments:
            print("Invalid Department ID")
            return
    if major_id is None:
        filtered_majors = {mid: m for mid, m in majors.items() if m["dep_id"] == dep_id}
        print("\nMajors:")
        for mid, m in filtered_majors.items():
            print(f"ID: {mid} | Name: {m['name']}")
        try:
            major_id = int(input("Enter Major ID: "))
        except ValueError:
            print("Major ID must be a number")
            return
        if str(major_id) not in filtered_majors:
            print("Invalid Major ID")
            return

    # -------- Student Name --------
    name = input("Enter Student Name: ").strip()
    if not name:
        print("Student name cannot be empty")
        return

    # -------- Gender Selection --------

    print("\nSelect Gender:")
    for g_id, g_name in GENDERS.items():
        print(f"{g_id}: {g_name}")
    try:
        gender_id = int(input("Enter Gender (1-2): "))
    except ValueError:
        print("Gender must be a number")
        return
    if gender_id not in GENDERS:
        print("Invalid Gender")
        return
    gender = GENDERS[gender_id]

    # -------- Generate New ID --------
    new_id = generate_new_id(student)

    # -------- Add Student --------
    student[new_id] = {
        "school_id": school_id,
        "dep_id": dep_id,
        "major_id": major_id,
        "student_name": name,
        "gender": gender
    }

    with open(FILE_STUDENTS, "w", encoding="utf-8") as f:
        json.dump(student, f, indent=4, ensure_ascii=False)

    print(f"✅ Student '{name}' added successfully!")

    return  new_id

def add_SESSIONS():
    sessions = load_sessions()  # Load existing sessions
    
    print("\n====================== ADD SESSION =================")
    
    # Select Class
    print("\nAvailable Classes:")
    for cid, cname in CLASSES.items():
        print(f"{cid}: {cname}")
    try:
        class_id = int(input("Enter Class ID: "))
    except ValueError:
        print("Class ID must be a number")
        return
    if class_id not in CLASSES:
        print("Invalid Class ID")
        return
    
    class_code = CLASSES[class_id]
    shift = get_class_shift(class_code)
    # time_info = get_class_time(class_code) # Unused variable
    
    # Enter Subject
    subjects = load_subjects()
    print("\nAvailable Subjects:")
    for sid, s in subjects.items():
        print(f"{sid}: {s['subject_name']} ({get_class_shift(CLASSES.get(class_id, 'SLS'))})")
    try:
        subject_id = int(input("Enter Subject ID: "))
    except ValueError:
        print("Subject ID must be a number")
        return
    if str(subject_id) not in subjects:
        print("Invalid Subject ID")
        return
    
    # Enter Day using Day dictionary
    print("\nAvailable Days:")
    for d_id, d_name in Day.items():
        print(f"{d_id}: {d_name}")
    try:
        day_id = int(input("Enter Day ID (1-7): "))
    except ValueError:
        print("Day must be a number")
        return
    if day_id not in Day:
        print("Invalid Day ID")
        return
    day = Day[day_id]
    
    # Enter Session Number
    try:
        session_num = int(input("Enter Session Number for the day (1 or 2): "))
    except ValueError:
        print("Session number must be 1 or 2")
        return
    if session_num not in [1, 2]:
        print("Invalid session number")
        return
    
    # Check for overlap
    for s in sessions.values():
        if s["class_id"] == class_id and s["day"] == day and s["session_num"] == session_num:
            print(f"❌ Conflict: Class {class_code} already has a session at {DAILY_SCHEDULE[class_code[0]][session_num-1]} on {day}")
            return
    
    # Create session ID
    new_id = generate_new_id(sessions)
    
    # Get session time
    shift_letter = class_code[0] if class_code != "SLS" else "SLS"
    session_time = DAILY_SCHEDULE.get(shift_letter, ["Unknown"])[session_num - 1]
    
    # Add session
    sessions[new_id] = {
        "class_id": class_id,
        "class_code": class_code,
        "shift": shift,
        "subject_id": subject_id,
        "subject_name": subjects[str(subject_id)]["subject_name"],
        "day": day,
        "session_num": session_num,
        "time": session_time,
        "duration": SESSION_DURATION
    }
    
    # Save
    with open(FILE_SESSIONS, "w", encoding="utf-8") as f:
        json.dump(sessions, f, indent=4, ensure_ascii=False)
    
    print(f"✅ Session for '{subjects[str(subject_id)]['subject_name']}' added successfully for {class_code} on {day} ({session_time})")
    
    return new_id


def add_score():
    print("\n================== ADD STUDENT SCORE ==================")
    students = load_students()
    subjects = load_subjects()
    scores = load_json_file(FILE_SCORES) # Ensure you have a loader for this

    if not students or not subjects:
        print("❌ Missing Students or Subjects data.")
        return

    student_id = input("Enter Student ID: ").strip()
    if student_id not in students:
        print("❌ Invalid Student ID.")
        return
    print(f"Selected: {students[student_id]['student_name']}")

    # 2. Select Subject
    subject_id = input("Enter Subject ID: ").strip()
    if subject_id not in subjects:
        print("❌ Invalid Subject ID.")
        return
    print(f"Subject: {subjects[subject_id]['subject_name']}")

    # 3. Enter Score Details
    score_type = input("Score Type (Midterm/Final/Quiz): ").strip()
    try:
        score_value = float(input("Enter Score (0-100): "))
    except ValueError:
        print("❌ Score must be a number.")
        return

    # 4. Save
    # Create a unique ID like: score_STUDENTID_SUBJECTID_TYPE
    new_id = f"score_{student_id}_{subject_id}_{score_type}"
    
    scores[new_id] = {
        "student_id": student_id,
        "student_name": students[student_id]['student_name'],
        "subject_id": subject_id,
        "subject_name": subjects[subject_id]['subject_name'],
        "type": score_type,
        "value": score_value
    }

    with open(FILE_SCORES, "w", encoding="utf-8") as f:
        json.dump(scores, f, indent=4, ensure_ascii=False)
    
    print("✅ Score added successfully!")
    go_back()