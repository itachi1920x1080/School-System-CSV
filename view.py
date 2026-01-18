from load import *
from file import *
from Next_id import*
from backup_in_love import go_back

def view_all_schools():
    print("\n================== VIEW ALL SCHOOLS =================")
    schools = load_date(FILE_SCHOOLS)
    
    if not schools:
        print("No schools found.")
        return

    print(f"{'ID':<10} | {'School Name'}")
    print("-" * 40)
    for sid, name in schools.items():
        print(f"{sid:<10} | {name}")

def view_all_departments():
    print("\n================== VIEW ALL DEPARTMENTS =================")
    departments = load_departments()
    schools = load_date(FILE_SCHOOLS)
    if not departments:
        print("No departments found.")
        return

    print(f"{'ID':<5} | {'School':<20} | {'Department Name'}")
    print("-" * 60)
    
    for dep_id, data in departments.items():
        school_name = schools.get(str(data['school_id']), "Unknown")
        print(f"{dep_id:<5} | {school_name:<20} | {data['name']}")

def view_all_majors():
    print("\n================== VIEW ALL MAJORS =================")
    majors = load_majors()
    departments = load_departments()

    if not majors:
        print("No majors found.")
        return

    print(f"{'ID':<5} | {'Department':<20} | {'Major Name'}")
    print("-" * 60)

    for major_id, data in majors.items():
        dep_name = departments.get(str(data['dep_id']), {}).get('name', "Unknown")
        print(f"{major_id:<5} | {dep_name:<20} | {data['name']}")

def view_all_teachers():
    print("\n================== VIEW ALL TEACHERS =================")
    teachers = load_teachers()
    majors = load_majors()

    if not teachers:
        print("No teachers found.")
        return

    print(f"{'ID':<5} | {'Major':<20} | {'Teacher Name'}")
    print("-" * 60)

    for tid, data in teachers.items():
        major_name = majors.get(str(data['major_id']), {}).get('name', "Unknown")
        print(f"{tid:<5} | {major_name:<20} | {data['name']}")

def view_all_classes():
    print("\n================== VIEW ALL CLASSES =================")
    classes = load_classes()
    
    if not classes:
        print("No classes found.")
        return

    print(f"{'ID':<5} | {'Class Name':<20} | {'School ID'}")
    print("-" * 50)
    
    for cid, data in classes.items():
        # Safe get: tries 'class_name', falls back to 'name', then 'Unknown'
        name = data.get('class_name', data.get('name', 'Unknown'))
        sid = data.get('school_id', '-')
        print(f"{cid:<5} | {name:<20} | {sid}")

def view_all_subjects():
    print("\n================== VIEW ALL SUBJECTS =================")
    subjects = load_subjects()
    
    if not subjects:
        print("No subjects found.")
        return

    print(f"{'ID':<5} | {'Year':<10} | {'Subject Name'}")
    print("-" * 50)
    for sid, data in subjects.items():
        print(f"{sid:<5} | {data.get('year_name', 'N/A'):<10} | {data['subject_name']}")



def view_all_sessions():
    print("\n================== VIEW ALL SESSIONS =================")
    sessions = load_sessions()
    
    if not sessions:
        print("No sessions found.")
        return

    print(f"{'Class':<10} | {'Day':<10} | {'Time':<15} | {'Subject'}")
    print("-" * 60)
    for sid, data in sessions.items():
        print(f"{data['class_code']:<10} | {data['day']:<10} | {data['time']:<15} | {data['subject_name']}")

def view_all_students():
    print("\n================== VIEW ALL STUDENTS =================")
    students = load_students()
    majors = load_majors()

    if not students:
        print("No students found.")
        return

    print(f"{'ID':<5} | {'Major':<20} | {'Student Name':<20} |{'Gender':<10}")
    print("-" * 60)
    
    for sid, data in students.items():
        major_name = majors.get(str(data['major_id']), {}).get('name', "Unknown")
        print(f"{sid:<5} | {major_name:<20} | {data['student_name']} | {data['gender']}")


def view_all_attendance():
    print("\n================== VIEW ATTENDANCE RECORDS ==================")
    
    # 1. Load Data
    attendance_data = load_attendance()
    
    if not attendance_data:
        print("❌ No attendance records found.")
        return

    # 2. Display Summary of Records
    print(f"{'ID':<5} | {'Date':<12} | {'Class':<15} | {'Subject':<20} | {'Present/Absent'}")
    print("-" * 85)

    records_list = []
    
    for i, (record_id, data) in enumerate(attendance_data.items(), 1):
        records_list.append((record_id, data))
        
        date = data.get('date', 'N/A')
        cls = data.get('class_name', 'N/A')
        subj = data.get('subject_name', 'N/A')
        stats = f"{data.get('total_present',0)} P / {data.get('total_absent',0)} A"
        
        print(f"{i:<5} | {date:<12} | {cls:<15} | {subj:<20} | {stats}")

    # 3. Select a Record to View Details
    print("\n-------------------------------------------------------------")
    choice = input("Enter Row Number to view details (or '0' to exit): ").strip()

    if choice == '0':
        return

    try:
        index = int(choice) - 1
        if 0 <= index < len(records_list):
            selected_id, selected_data = records_list[index]
            
            # 4. Show Details
            print(f"\n--- Details for {selected_data.get('class_name')} on {selected_data.get('date')} ---")
            print(f"Subject: {selected_data.get('subject_name')}")
            print("-" * 40)
            print(f"{'Student Name':<25} | {'Status'}")
            print("-" * 40)
            
            details = selected_data.get('details', {})
            for sid, info in details.items():
                status = info.get('status', 'Unknown')
                # Optional: Color coding symbol
                symbol = "✅" if status == "Present" else "❌" if status == "Absent" else "⚠️"
                print(f"{info.get('name'):<25} | {symbol} {status}")
                
        else:
            print("❌ Invalid row number.")
    except ValueError:
        print("❌ Invalid input. Please enter a number.")


def  view_all_SESSIONS():
    print("\n================== VIEW ALL SESSIONS ==================")
    
    sessions = load_sessions()
    
    if not sessions:
        print("❌ No sessions found.")
        return

    print(f"{'ID':<5} | {'Class':<15} | {'Subject':<20} | {'Day':<10} | {'Time'}")
    print("-" * 75)

    sorted_sessions = sorted(
        sessions.items(), 
        key=lambda item: (item[1].get('class_code', ''), item[1].get('day', ''))
    )

    for s_id, data in sorted_sessions:
        class_code = data.get('class_code', 'N/A')
        subject = data.get('subject_name', 'N/A')
        day = data.get('day', 'N/A')
        time = data.get('time', 'N/A')
        
        if len(subject) > 20:
            subject = subject[:17] + "..."

        print(f"{s_id:<5} | {class_code:<15} | {subject:<20} | {day:<10} | {time}")

def view_dashboard():
    print("\n================== SYSTEM DASHBOARD ==================")
    
    # Load all data
    schools = load_date(FILE_SCHOOLS)
    students = load_students()
    teachers = load_teachers()
    classes = load_classes()
    
    # Calculate counts
    total_schools = len(schools)
    total_students = len(students)
    total_teachers = len(teachers)
    total_classes = len(classes)
    
    # Display nicely
    print(f"🏫 Total Schools:    {total_schools}")
    print(f"👨‍🏫 Total Teachers:   {total_teachers}")
    print(f"🎓 Total Students:   {total_students}")
    print(f"📘 Total Classes:    {total_classes}")
    
    print("-" * 40)
    print("System Status: 🟢 ONLINE")
    print(f"Database Path: {FILE_FOLDER}")
    print("======================================================")
    go_back()


def view_all_scores():
    print("\n================== 📊 VIEW STUDENT SCORES ==================")
    
    scores = load_scores()
    
    if not scores:
        print("❌ No scores found.")
        go_back()
        return

    print(f"{'Student Name':<20} | {'Subject':<20} | {'Type':<10} | {'Score'}")
    print("-" * 65)

    sorted_scores = sorted(
        scores.values(), 
        key=lambda x: (x.get('student_name', ''), x.get('subject_name', ''))
    )

    for s in sorted_scores:
        student = s.get('student_name', 'Unknown')
        subject = s.get('subject_name', 'Unknown')
        s_type = s.get('type', '-')
        value = s.get('value', 0)
        
        status_symbol = ""
        if isinstance(value, (int, float)):
             if value < 50: status_symbol = "⚠️"
        
        if len(student) > 20: student = student[:17] + "..."
        if len(subject) > 20: subject = subject[:17] + "..."

        print(f"{student:<20} | {subject:<20} | {s_type:<10} | {value} {status_symbol}")

    go_back()
    