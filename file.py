import os
from datetime import time

FILE_FOLDER = "Data"
os.makedirs(FILE_FOLDER, exist_ok=True)

FILE_SCHOOLS = os.path.join(FILE_FOLDER, "Schools.txt")
FILE_DEPARTMENTS = os.path.join(FILE_FOLDER, "Departments.txt")
FILE_MAJORS = os.path.join(FILE_FOLDER, "Majors.txt")
FILE_SUBJECTS = os.path.join(FILE_FOLDER, "Subjects.txt")
FILE_POSITION = os.path.join(FILE_FOLDER, "Position.txt")
FILE_TEACHERS = os.path.join(FILE_FOLDER, "Teachers.txt")
FILE_CLASSES = os.path.join(FILE_FOLDER, "Classes.txt")
FILE_STUDENTS = os.path.join(FILE_FOLDER, "Students.txt")
FILE_ATTENDANCE = os.path.join(FILE_FOLDER, "Attendance.txt")
FILE_SCORES = os.path.join(FILE_FOLDER, "Scores.txt")
FILE_NOTES = os.path.join(FILE_FOLDER, "ClassNotes.txt")
FILE_SESSIONS = os.path.join(FILE_FOLDER, "Sessions.txt")


CLASSES = {
    1: "M1", 2: "M2", 3: "M3", 4: "M4", 5: "M5",
    6: "M6", 7: "M7", 8: "M8", 9: "M9",
    10: "A1", 11: "A2", 12: "A3", 13: "A4", 14: "A5",
    15: "A6", 16: "A7", 17: "A8", 18: "A9",
    19: "E1", 20: "E2", 21: "E3", 22: "E4", 23: "E5",
    24: "E6", 25: "E7", 26: "E8", 27: "E9",
    28: "SLS"
}


GENDERS={
    1: "Male" or "M",
    2: "Female " or "F"
    }
SESSION_DURATION = 90  # minutes

DAILY_SCHEDULE = {
    "M": ["07:30 AM - 09:00 AM", "09:00 AM - 10:30 AM"],  # 2 sessions
    "A": ["02:30 PM - 04:00 PM", "04:00 PM - 05:30 PM"],
    "E": ["06:30 PM - 08:00 PM", "08:00 PM - 09:30 PM"]
}

TIME_CLASS = {
    "M": {"start": "07:30 AM", "end": "10:30 AM"},
    "A": {"start": "02:30 PM", "end": "04:30 PM"},
    "E": {"start": "06:30 PM", "end": "08:30 PM"},
    "SLS": {"start": None, "end": None}
}

def get_class_time(class_code):
    if class_code == "SLS":
        return TIME_CLASS["SLS"]
    elif class_code.startswith("M"):
        return TIME_CLASS["M"]
    elif class_code.startswith("A"):
        return TIME_CLASS["A"]
    elif class_code.startswith("E"):
        return TIME_CLASS["E"]
    return None

def get_class_shift(class_code):
    if class_code == "SLS":
        return "Scholarship"
    elif class_code.startswith("M"):
        return "Morning"
    elif class_code.startswith("A"):
        return "Afternoon"
    elif class_code.startswith("E"):
        return "Evening"
    return "Unknown"


YEARS ={
    1: "First Year",
    2: "Second Year",
    3: "Third Year",
    4: "Fourth Year"
}

Day ={
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday"
    }