from load import *
from file import *
from backup_include import go_back 

# ==========================================
# 1. SEARCH STUDENT (Specific & Formatted)
# ==========================================
def search_student():
    print("\n================== 🔍 SEARCH STUDENT ==================")
    students = load_students()
    schools = load_date(FILE_SCHOOLS)
    
    if not students:
        print("❌ No students found.")
        go_back()
        return

    query = input("Enter Name or ID to search: ").strip().lower()
    
    print(f"\nResults for '{query}':")
    print(f"{'ID':<6} | {'Name':<20} | {'School'}")
    print("-" * 50)
    
    found = False
    for sid, s in students.items():
        name = s['student_name'].lower()
        if query in sid.lower() or query in name:
            school_name = schools.get(str(s.get('school_id')), "Unknown")
            print(f"{sid:<6} | {s['student_name']:<20} | {school_name}")
            found = True
            
    if not found:
        print("❌ No matches found.")
    go_back()

# ==========================================
# 2. SEARCH TEACHER (Specific & Formatted)
# ==========================================
def search_teacher():
    print("\n================== 🔍 SEARCH TEACHER ==================")
    teachers = load_teachers()
    
    if not teachers:
        print("❌ No teachers found.")
        go_back()
        return

    query = input("Enter Teacher Name or ID: ").strip().lower()
    
    print(f"\n{'ID':<6} | {'Name':<20} | {'Phone/Email'}")
    print("-" * 50)
    
    found = False
    for tid, t in teachers.items():
        name = t['name'].lower()
        if query in tid.lower() or query in name:
            contact = t.get('phone', t.get('email', '-'))
            print(f"{tid:<6} | {t['name']:<20} | {contact}")
            found = True
            
    if not found:
        print("❌ No matches found.")
    go_back()

# ==========================================
# 3. SEARCH CLASS (Specific & Formatted)
# ==========================================
def search_class():
    print("\n================== 🔍 SEARCH CLASS ==================")
    classes = load_classes()
    
    if not classes:
        print("❌ No classes found.")
        go_back()
        return

    query = input("Enter Class Name (e.g., M1, Y2): ").strip().lower()
    
    print(f"\n{'ID':<6} | {'Class Name':<20} | {'Room'}")
    print("-" * 50)
    
    found = False
    for cid, c in classes.items():
        c_name = c.get('class_name', c.get('name', '')).lower()
        if query in cid.lower() or query in c_name:
            room = c.get('room', '-')
            print(f"{cid:<6} | {c.get('class_name'):<20} | {room}")
            found = True
            
    if not found:
        print("❌ No matches found.")
    go_back()

# ==========================================
# 4. GENERAL SEARCH (Fallback for Schools/Depts)
# ==========================================
def search_general(entity_name, data_dict):
    print(f"\n=== SEARCH {entity_name.upper()} ===")
    if not data_dict:
        print(f"No {entity_name}s found.")
        go_back()
        return

    query = input(f"Enter {entity_name} Name or ID to search: ").lower()
    found = False
    
    print(f"\nResults for '{query}':")
    for item_id, item_data in data_dict.items():
        # Handle dicts vs strings
        if isinstance(item_data, dict):
            values = " ".join([str(v).lower() for v in item_data.values()])
            if query in str(item_id).lower() or query in values:
                print(f"ID: {item_id} | Data: {item_data}")
                found = True
        else:
            if query in str(item_id).lower() or query in str(item_data).lower():
                print(f"ID: {item_id} | Name: {item_data}")
                found = True
    
    if not found:
        print("No matches found.")
    go_back()