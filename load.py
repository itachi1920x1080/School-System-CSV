import json
import os
from file import *

def load_json_file(filename):
    if not os.path.exists(filename):
        return {}
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print(f"⚠️ Warning: Could not decode JSON from {filename}. Returning empty data.")
        return {}
    except Exception as e:
        print(f"⚠️ Error reading {filename}: {e}")
        return {}


def load_date(filename=FILE_SCHOOLS): 
    return load_json_file(filename)

def load_departments():
    return load_json_file(FILE_DEPARTMENTS)

def load_majors():
    return load_json_file(FILE_MAJORS)

def load_teachers():
    return load_json_file(FILE_TEACHERS)

def load_classes():
    return load_json_file(FILE_CLASSES)

def load_subjects():
    return load_json_file(FILE_SUBJECTS)

def load_students():
    return load_json_file(FILE_STUDENTS)

def load_sessions():
    return load_json_file(FILE_SESSIONS)
def load_attendance():
    return load_json_file(FILE_ATTENDANCE)
def load_scores():
    if not os.path.exists(FILE_SCORES): return {}
    try:
        with open(FILE_SCORES, "r", encoding="utf-8") as f: return json.load(f)
    except: return {}