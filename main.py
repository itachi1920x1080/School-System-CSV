from Functions import *
from delete import *
from load import *
from update import *
from view import *
from search import *
from file import *
from backup_in_love import *
from Take_Attendance import *
from export_data import *
from view_student_profile import *
import os

def main():
    while True:
        print("\n=== SCHOOL SYSTEM (JSON EDITION) ===")
        print("1.  Setup (School/Dept/Major/Teacher/Class/Subject)")
        print("2.  Add (Student/Attendance/Score/Notes)")
        print("3.  View (All Data)")
        print("4.  Update (All Data)")
        print("5.  Delete (All Data)")
        print("6.  Search (All Data)")
        print("7.  Exit")
        print("8.  Clear Screen")

        choice = input("Enter Choice: ")

        # ====================================================
        # 1. SETUP (ADD STRUCTURAL DATA)
        # ====================================================
        if choice == "1":
            print("\n--- SETUP MENU ---")
            print("1. School")
            print("2. Department")
            print("3. Major")
            print("4. Teacher")
            print("5. Class")
            print("6. Subject")
            print("7. Sessions")
            
            c1 = input("Enter Choice: ")
            
            if c1 == "1": add_school()
            elif c1 == "2": add_department()
            elif c1 == "3": add_major()
            elif c1 == "4": add_teacher()
            
            elif c1 == "5":
                print("\n1. Add One Class Manually")
                print("2. Auto-Generate All Classes for a Major")
                ac = input("Enter Choice: ")
                if ac == "1": add_class()
                elif ac == "2": 
                    schools = load_date(FILE_SCHOOLS)
                    print("Please ensure you have selected the correct IDs.")
                    add_class()
            
            elif c1 == "6": add_subject()
            elif c1 == "7": add_SESSIONS()

        # ====================================================
        # 2. ADD (ADD TRANSACTIONAL DATA)
        # ====================================================
        elif choice == "2":
            print("\n--- ADD DATA MENU ---")
            print("1. Student")
            print("2. Attendance (Coming Soon)")
            print("3. Score (Coming Soon)")
            
            c2 = input("Enter Choice: ")
            if c2 == "1": add_student()
            elif c2 == "2":
                take_attendance()
                go_back()
            elif c2 == "3":
                add_score()
            elif c2 == "4":
                export_students_to_csv()
            else: print("Feature currently under development.")

        # ====================================================
        # 3. VIEW (READ DATA)
        # ====================================================
        elif choice == "3":
            print("\n--- VIEW MENU ---")
            print("0. Dashboard")
            print("1. Schools")
            print("2. Departments")
            print("3. Majors")
            print("4. Teachers")
            print("5. Classes")
            print("6. Students")
            print("7. Subjects")
            print("8. Sessions")
            print("9. Attendance")
            print("10. Scores")
            print("11. Score By Student")
            print("12. Student Profile")
            print("13. Back")
            
            c3 = input("Enter Choice: ")
            if c3 == "0":
                view_dashboard()
            elif c3 == "1": view_all_schools()
            elif c3 == "2": view_all_departments()
            elif c3 == "3": view_all_majors()
            elif c3 == "4": view_all_teachers()
            elif c3 == "5": view_all_classes()
            elif c3 == "6": view_all_students()
            elif c3 == "7": view_all_subjects()
            elif c3 == "8": view_all_SESSIONS()
            elif c3 =="9":  view_all_attendance()
            elif c3 == "10": view_all_scores()
            elif c3 =="11":view_score_by_student()
            elif c3 == "12": view_student_profile()
            elif c3 == "13": go_back()

        # ====================================================
        # 4. UPDATE (EDIT DATA)
        # ====================================================
        elif choice == "4":
            print("\n--- UPDATE MENU ---")
            print("1. School")
            print("2. Department")
            print("3. Major")
            print("4. Teacher")
            print("5. Class")
            print("6. Student")
            
            c4 = input("Enter Choice: ")
            if c4 == "1": update_school()
            elif c4 == "2": update_department()
            elif c4 == "3": update_major()
            elif c4 == "4": update_teacher()
            elif c4 == "5": update_class()
            elif c4 == "6": update_student()

        # ====================================================
        # 5. DELETE (REMOVE DATA)
        # ====================================================
        elif choice == "5":
            print("\n--- DELETE MENU ---")
            print("1. School")
            print("2. Department")
            print("3. Major")
            print("4. Teacher")
            print("5. Class")
            print("6. Student")
            
            c5 = input("Enter Choice: ")
            if c5 == "1": delete_school()
            elif c5 == "2": delete_department()
            elif c5 == "3": delete_major()
            elif c5 == "4": delete_teacher()
            elif c5 == "5":
                print("1. Delete One Class")
                print("2. Delete ALL Classes")
                dc = input("Choice: ")
                if dc == "1": delete_class()
                elif dc == "2": delete_all_classes()
            elif c5 == "6": delete_student()

        # ====================================================
        # 6. SEARCH (FIND DATA)
        # ====================================================
        elif choice == "6":
            print("\n--- 🔍 SEARCH MENU ---")
            print("1. Search Student")
            print("2. Search Teacher")
            print("3. Search Class")
            print("4. Search School (General)")
            print("5. Search Department (General)")
            
            c6 = input("Enter Choice: ")
            
            if c6 == "1":
                search_student()
            elif c6 == "2":
                search_teacher()
            elif c6 == "3":
                search_class()
            elif c6 == "4":
                # Use the general function for simple lists like Schools
                search_general("School", load_date(FILE_SCHOOLS))
            elif c6 == "5":
                search_general("Department", load_departments())
            else:
                print("Invalid choice.")



        # ====================================================
        # 7. EXIT
        # ====================================================
        elif choice == "7":
            print("Exiting System. Goodbye!")
            break

        # ====================================================
        # 8. CLEAR SCREEN
        # ====================================================
        elif choice == "8":
            print("\n--- SYSTEM TOOLS ---")
            print("1. Create Backup")
            print("2. Restore Data")
            print("3. Clear Screen")
            
            tool_choice = input("Enter Choice: ")
            
            if tool_choice == "1":
                create_backup()
            elif tool_choice == "2":
                restore_backup()
            elif tool_choice == "3":
                os.system("cls" if os.name == "nt" else "clear")
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()