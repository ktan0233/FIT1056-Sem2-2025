# pst2_main.py - Merged persistent MSMS (dict-based, no Management/Security)

import json
import datetime
import os

DATA_FILE = "msms.json"
app_data = {}  # single source of truth


# -----------------------
# Persistence
# -----------------------
def load_data(path=DATA_FILE):
    """Load app_data from JSON file or initialize default structure."""
    global app_data
    if os.path.exists(path):
        try:
            with open(path, 'r') as f:
                app_data = json.load(f)
            print("Data loaded successfully.")
        except Exception as e:
            print("Error loading data file:", e)
            initialize_default_data()
    else:
        print("Data file not found. Initializing with default structure.")
        initialize_default_data()

    # Ensure required keys exist (for backward compatibility)
    defaults = {
        "students": [],
        "teachers": [],
        "attendance": [],
        "next_student_id": 1,
        "next_teacher_id": 1
    }
    for k, v in defaults.items():
        if k not in app_data:
            app_data[k] = v


def initialize_default_data():
    global app_data
    app_data = {
        "students": [],
        "teachers": [],
        "attendance": [],
        "next_student_id": 1,
        "next_teacher_id": 1
    }


def save_data(path=DATA_FILE):
    """Write app_data to the JSON file (pretty printed)."""
    try:
        with open(path, 'w') as f:
            json.dump(app_data, f, indent=4)
        print("Data saved successfully.")
    except Exception as e:
        print("Error saving data:", e)


# -----------------------
# Helper finders
# -----------------------
def find_student_by_id(student_id):
    for s in app_data["students"]:
        if s["id"] == student_id:
            return s
    return None


def find_teacher_by_id(teacher_id):
    for t in app_data["teachers"]:
        if t["id"] == teacher_id:
            return t
    return None


# -----------------------
# Core CRUD & operations
# -----------------------
def add_teacher(name, speciality, password):
    """Create a teacher dict and append to app_data['teachers']"""
    tid = app_data["next_teacher_id"]
    teacher = {
        "id": tid,
        "name": name.strip().title(),
        "speciality": speciality.strip().title(),
        "password": password,
        "instrument_list": []
    }
    app_data["teachers"].append(teacher)
    app_data["next_teacher_id"] += 1
    save_data()
    print(f"Core: Teacher '{teacher['name']}' added successfully.")


def update_teacher(teacher_id, **fields):
    """Update teacher dictionary fields (name, speciality, password, instrument_list)."""
    teacher = find_teacher_by_id(teacher_id)
    if not teacher:
        print(f"Error: Teacher ID {teacher_id} not found.")
        return False
    # Only allow certain fields to be updated to avoid corruption
    allowed = {"name", "speciality", "password", "instrument_list"}
    for k, v in fields.items():
        if k in allowed:
            # Normalization for certain fields:
            if k in ("name", "speciality") and isinstance(v, str):
                teacher[k] = v.strip().title()
            else:
                teacher[k] = v
    save_data()
    print(f"Teacher {teacher_id} updated.")
    return True


def remove_teacher(teacher_id):
    before = len(app_data["teachers"])
    app_data["teachers"] = [t for t in app_data["teachers"] if t["id"] != teacher_id]
    after = len(app_data["teachers"])
    if after < before:
        save_data()
        print(f"Teacher ID {teacher_id} removed.")
    else:
        print(f"Teacher ID {teacher_id} not found.")


def remove_student(student_id):
    before = len(app_data["students"])
    app_data["students"] = [s for s in app_data["students"] if s["id"] != student_id]
    after = len(app_data["students"])
    if after < before:
        save_data()
        print(f"Student ID {student_id} removed.")
    else:
        print(f"Student ID {student_id} not found.")


# -----------------------
# Enrollment, register, instruments
# -----------------------
def front_desk_register(name, instrument, password):
    """Register a new student (dict) and enroll them in instrument."""
    name_norm = name.strip().title()
    instrument_norm = instrument.strip().title()

    if not name_norm or not instrument_norm:
        print("Error: Name and instrument cannot be empty.")
        return None

    sid = app_data["next_student_id"]
    student = {
        "id": sid,
        "name": name_norm,
        "password": password,
        "enrolled_in": []
    }
    app_data["students"].append(student)
    app_data["next_student_id"] += 1

    # enroll
    front_desk_enrol(student["id"], instrument_norm)

    save_data()
    print(f"Front Desk: Successfully registered '{name_norm}' and enrolled them in '{instrument_norm}'.")
    return student


def front_desk_enrol(student_id, instrument):
    """Enroll existing student in an instrument."""
    student = find_student_by_id(student_id)
    if student:
        inst_norm = instrument.strip().title()
        if inst_norm not in student.get("enrolled_in", []):
            student.setdefault("enrolled_in", []).append(inst_norm)
            save_data()
            print(f"Front Desk: Enrolled student {student_id} in '{inst_norm}'.")
        else:
            print(f"Student {student_id} is already enrolled in '{inst_norm}'.")
    else:
        print(f"Error: Student ID {student_id} not found.")


def front_desk_lookup(term):
    """Search students and teachers by name/speciality."""
    print(f"\n--- Performing lookup for '{term}' ---")
    find_students(term)
    find_teachers(term)


# -----------------------
# Attendance & Card printing
# -----------------------
def check_in(student_id, course_id, timestamp=None):
    """Record student's attendance."""
    if timestamp is None:
        timestamp = datetime.datetime.now().isoformat()
    record = {
        "student_id": student_id,
        "course_id": course_id,
        "timestamp": timestamp
    }
    app_data.setdefault("attendance", []).append(record)
    save_data()
    print(f"Receptionist: Student {student_id} checked into {course_id} at {timestamp}.")


def print_student_card(student_id):
    """Create a text badge for a student."""
    student = find_student_by_id(student_id)
    if not student:
        print(f"Error: Could not print card, student {student_id} not found.")
        return
    filename = f"{student_id}_card.txt"
    try:
        with open(filename, 'w') as f:
            f.write("========================\n")
            f.write("  MUSIC SCHOOL ID BADGE\n")
            f.write("========================\n")
            f.write(f"ID: {student['id']}\n")
            f.write(f"Name: {student['name']}\n")
            enrolled = student.get("enrolled_in", [])
            f.write(f"Enrolled In: {', '.join(enrolled)}\n")
        print(f"Printed student card to {filename}.")
    except Exception as e:
        print("Error printing student card:", e)


# -----------------------
# Listing & Finding utilities
# -----------------------
def list_students():
    print("\n--- Student List ---")
    studs = app_data.get("students", [])
    if not studs:
        print("No students in the system.")
        return
    for s in studs:
        print(f"  ID: {s['id']}, Name: {s['name']}, Enrolled in: {s.get('enrolled_in', [])}")


def list_teachers():
    print("\n--- Teacher List ---")
    tchs = app_data.get("teachers", [])
    if not tchs:
        print("No teachers in the system.")
        return
    for t in tchs:
        print(f"  ID: {t['id']}, Name: {t['name']}, Speciality: {t['speciality']}, Instruments: {t.get('instrument_list', [])}")


def find_students(term):
    print(f"\n--- Finding Students matching '{term}' ---")
    term_l = term.lower()
    found = []
    for s in app_data.get("students", []):
        if term_l in s.get("name", "").lower():
            found.append(s)
    if not found:
        print("No result found")
    else:
        for s in found:
            print(f"  ID: {s['id']}, Name: {s['name']}, Enrolled in: {s.get('enrolled_in', [])}")


def find_teachers(term):
    print(f"\n--- Finding Teachers matching '{term}' ---")
    term_l = term.lower()
    found = []
    for t in app_data.get("teachers", []):
        if term_l in t.get("name", "").lower() or term_l in t.get("speciality", "").lower():
            found.append(t)
    if not found:
        print("No result found.")
    else:
        for t in found:
            print(f"  ID: {t['id']}, Name: {t['name']}, Speciality: {t['speciality']}, Instruments: {t.get('instrument_list', [])}")


# -----------------------
# Login & Authentication
# -----------------------
def student_login(student_id, password):
    student = find_student_by_id(student_id)
    if student and student.get("password") == password:
        print(f"Student login successful: {student['name']}")
        return student
    else:
        print("Invalid student ID or password.")
        return None


def teacher_login(teacher_id, password):
    teacher = find_teacher_by_id(teacher_id)
    if teacher and teacher.get("password") == password:
        print(f"Teacher login successful: {teacher['name']}")
        return teacher
    else:
        print("Invalid teacher ID or password.")
        return None


# -----------------------
# Teacher instrument helpers
# -----------------------
def teacher_add_instrument(teacher_id, instrument):
    teacher = find_teacher_by_id(teacher_id)
    if not teacher:
        print(f"Teacher ID {teacher_id} not found.")
        return
    inst = instrument.strip().title()
    if inst not in teacher.setdefault("instrument_list", []):
        teacher["instrument_list"].append(inst)
        save_data()
        print(f"{inst} added to {teacher['name']}'s instrument list.")
    else:
        print(f"{teacher['name']} already teaches {inst}.")


def teacher_remove_instrument(teacher_id, instrument):
    teacher = find_teacher_by_id(teacher_id)
    if not teacher:
        print(f"Teacher ID {teacher_id} not found.")
        return
    inst = instrument.strip().title()
    if inst in teacher.get("instrument_list", []):
        teacher["instrument_list"].remove(inst)
        save_data()
        print(f"{inst} removed from {teacher['name']}'s instrument list.")
    else:
        print(f"{teacher['name']} does not teach {inst}.")


# -----------------------
# Menus (Student & Teacher)
# -----------------------
def student_menu(student):
    while True:
        print(f"\n--- Welcome, {student['name']} (Student) ---")
        print("1. View Enrolled Instruments")
        print("2. Search Person")
        print("3. Logout")

        choice = input("Choice: ")

        if choice == '1':
            print(f"Enrolled in: {student.get('enrolled_in', [])}")
        elif choice == '2':
            term = input("Enter search term: ")
            front_desk_lookup(term)
        elif choice == '3':
            print("Logging out...")
            break
        else:
            print("Invalid choice.")


def teacher_menu(teacher):
    while True:
        print(f"\n--- Welcome, {teacher['name']} (Teacher) ---")
        print("1. View Instruments")
        print("2. Add Instrument")
        print("3. Remove Instrument")
        print("4. Search Person")
        print("5. Logout")

        choice = input("Choice: ")
        if choice == '1':
            print(f"Instruments: {teacher.get('instrument_list', [])}")
        elif choice == '2':
            instrument = input("Instrument to add: ").title()
            teacher_add_instrument(teacher["id"], instrument)
        elif choice == '3':
            instrument = input("Instrument to remove: ").title()
            teacher_remove_instrument(teacher["id"], instrument)
        elif choice == '4':
            term = input("Enter search term: ")
            front_desk_lookup(term)
        elif choice == '5':
            print("Logging out...")
            break
        else:
            print("Invalid choice.")


# -----------------------
# Prepopulate (only if DB empty)
# -----------------------
def prepopulate_sample_data():
    """Add sample teachers and students only if lists are empty."""
    if not app_data.get("teachers"):
        add_teacher("Dr. Keys", "Piano", "key123")
        add_teacher("Ms. Fret", "Guitar", "fret123")
        add_teacher("Mr. Beat", "Drums", "beat456")
        add_teacher("Ms. Flute", "Flute", "flute789")
        add_teacher("Mr. Clef", "Violin", "clef456")
        add_teacher("Ms. Harmony", "Voice", "harmony789")
        add_teacher("Mr. Slide", "Trombone", "slide321")
        add_teacher("Ms. Aria", "Opera", "aria111")

    if not app_data.get("students"):
        front_desk_register("John Lennon", "Guitar", "john123")
        front_desk_register("Paul McCartney", "Bass", "paul123")
        front_desk_register("George Harrison", "Sitar", "george123")
        front_desk_register("Ringo Starr", "Drums", "ringo123")
        front_desk_register("Elton John", "Piano", "elton123")
        front_desk_register("Freddie Mercury", "Voice", "freddie123")
        front_desk_register("Jimi Hendrix", "Guitar", "jimi123")
        front_desk_register("Aretha Franklin", "Voice", "aretha123")
        front_desk_register("David Bowie", "Saxophone", "david123")
        front_desk_register("Stevie Wonder", "Keyboard", "stevie123")


# -----------------------
# Main application loop
# -----------------------
def main():
    load_data()
    prepopulate_sample_data()

    while True:
        print("\n===== MSMS Login Portal =====")
        print("0. Register New Student")
        print("1. Student Login")
        print("2. Teacher Login")
        print("3. Search Engine")
        print("q. Quit")

        choice = input("Select your role: ")
        if choice == '0':
            name = input("Name: ")
            instrument = input("Instrument: ")
            password = input("Password: ")
            front_desk_register(name, instrument, password)

        elif choice == '1':
            try:
                student_id = int(input("Student ID: "))
            except ValueError:
                print("Invalid ID format.")
                continue
            pwd = input("Password: ")
            student = student_login(student_id, pwd)
            if student:
                student_menu(student)

        elif choice == '2':
            try:
                teacher_id = int(input("Teacher ID: "))
            except ValueError:
                print("Invalid ID format.")
                continue
            pwd = input("Password: ")
            teacher = teacher_login(teacher_id, pwd)
            if teacher:
                teacher_menu(teacher)

        elif choice == '3':
            term = input("Enter search term: ")
            front_desk_lookup(term)

        elif choice.lower() == 'q':
            print("Goodbye!")
            break
        else:
            print("Invalid input. Try again.")


if __name__ == "__main__":
    main()
