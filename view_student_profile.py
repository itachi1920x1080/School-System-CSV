from load import *
from file import *
from backup_include import go_back 

def view_student_profile():
    print("\n================== 👤 STUDENT PROFILE ==================")
    
    students = load_students()
    schools = load_date(FILE_SCHOOLS)
    majors = load_majors()
    scores = load_scores()       
    attendance = load_attendance() 

    if not students:
        print("❌ No students found.")
        go_back()
        return

    query = input("Enter Student ID to view details: ").strip()
    
    if query not in students:
        print("❌ Student ID not found.")
        go_back()
        return

    s = students[query]
    
    school_name = schools.get(str(s.get('school_id')), "Unknown School")
    major_name = "Unknown Major"
    if str(s.get('major_id')) in majors:
        major_name = majors[str(s.get('major_id'))]['name']

    print("\n" + "="*40)
    print(f"🎓 STUDENT: {s['student_name'].upper()}")
    print("="*40)
    print(f"🆔 ID:        {query}")
    print(f"🏫 School:    {school_name}")
    print(f"📚 Major:     {major_name}")
    print("-" * 40)

    print("\n📊 ACADEMIC RECORD:")
    found_score = False
    for score in scores.values():
        if str(score.get('student_id')) == query:
            print(f"   • {score.get('subject_name'):<15}: {score.get('value')} ({score.get('type')})")
            found_score = True
    
    if not found_score:
        print("   (No scores recorded)")

    print("\n📅 ATTENDANCE SUMMARY:")
    present_count = 0
    absent_count = 0
    total_classes = 0
    
    for record in attendance.values():
        details = record.get('details', {})
        if query in details:
            status = details[query].get('status', 'Unknown')
            total_classes += 1
            if status == 'Present': present_count += 1
            elif status == 'Absent': absent_count += 1
    
    if total_classes > 0:
        rate = (present_count / total_classes) * 100
        print(f"   • Present: {present_count}")
        print(f"   • Absent:  {absent_count}")
        print(f"   • Rate:    {rate:.1f}%")
    else:
        print("   (No attendance records found)")
        
    print("="*40)
    go_back()


def view_score_by_student():
    print("\n================== 📊 VIEW SCORE (BY STUDENT) ==================")
    
    # 1. Load Data
    scores = load_scores()       # Ensure you have this in load.py or define it here
    students = load_students()

    if not scores:
        print("❌ No scores found in system.")
        go_back()
        return

    # 2. Get Student ID
    # Optional: Display student list first if needed, but for 'View One' we usually search.
    query_id = input("Enter Student ID: ").strip()

    if query_id not in students:
        print("❌ Student ID not found.")
        go_back()
        return
    
    student_name = students[query_id]['student_name']
    print(f"\nResults for: {student_name} (ID: {query_id})")
    print("-" * 50)
    print(f"{'Subject':<20} | {'Type':<10} | {'Score'}")
    print("-" * 50)

    # 3. Filter and Display
    found = False
    for score in scores.values():
        if str(score.get('student_id')) == query_id:
            subject = score.get('subject_name', 'Unknown')
            s_type = score.get('type', '-')
            value = score.get('value', 0)
            
            # Pass/Fail Indicator
            status = "✅" if value >= 50 else "⚠️"
            
            print(f"{subject:<20} | {s_type:<10} | {value} {status}")
            found = True
    
    if not found:
        print("   (No scores recorded for this student)")
    else:
        # Calculate Average
        # (Optional simple GPA logic)
        total = 0
        count = 0
        for score in scores.values():
            if str(score.get('student_id')) == query_id:
                total += float(score.get('value', 0))
                count += 1
        if count > 0:
            avg = total / count
            print("-" * 50)
            print(f"   AVERAGE SCORE: {avg:.2f}")

    go_back()