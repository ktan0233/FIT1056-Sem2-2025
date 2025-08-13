# pst2_main.py - The Persistent Application

import json
import datetime

DATA_FILE = "msms.json"
app_data = {} # This global dictionary will hold ALL our data.   
#---- modification----
# In my opinion, data saved and data loaded hould have a format, To:
#  increase readability,and prevent error
# Thus, i use a required keys and build a function

required_keys = {
    "students": list,
    "teachers": list,
    "attendance": list,
    "next_student_id": int,
    "next_teacher_id": int
}

def validate_data(data):
    if type(data) != dict:     #check type 
        return False

    for key in required_keys:
        if key not in data:
            return False
        if type(data[key]) != required_keys[key]:
            return False

    return True

        


# --- Core Persistence Engine ---
def load_data(path=DATA_FILE):
    """Loads all application data from a JSON file."""
    global app_data
    try:                    # try except function for detect error and retun the program to default without crashing
        with open(path, 'r',encoding='utf-8') as f:     # utf-8= unicode transformation format 8bits--- can store different language character and emoji and avoid corruption
            # TODO: Use json.load(f) to load the file's content into the global 'app_data' variable.
            app_data = json.load(f)
            if validate_data(app_data):
                print("Data loaded successfully.")
            else:
                print("Error, please check your data format. It should be like:\n " \
                "students: [...] \n" \
                "teachers: [...]  \n" \
                "attendance: [...] \n" \
                "next_student_id: 'number' \n" \
                "next_teacher_id: 'number")
    except FileNotFoundError:
        print("Data file not found. Initializing with default structure.")
        # TODO: If the file doesn't exist, initialize 'app_data' with a default dictionary.
        # It should have keys like: "students", "teachers", "attendance", "next_student_id", "next_teacher_id".
        # The lists should be empty and the IDs should start at 1.
        app_data = {
            "students": [],
            "teachers": [],
            "attendance": [],
            "next_student_id": 1,
            "next_teacher_id": 1
        }

def save_data(path=DATA_FILE):
    """Saves all application data to a JSON file."""
    # TODO: Open the file at 'path' in write mode ('w').
    # Use json.dump() to write the global 'app_data' dictionary to the file.
    # Use the 'indent=4' argument in json.dump() to make the file readable.
    if validate_data(app_data):
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(app_data, f, indent=4)
        print("Data saved successfully.")
    else:
        print("Error, please check your data format. It should be like:\n " \
        "students: [...] \n" \
        "teachers: [...]  \n" \
        "attendance: [...] \n" \
        "next_student_id: 'number' \n" \
        "next_teacher_id: 'number")



# --- Full CRUD for Core Data ---
# Note: We are now working with lists of dictionaries, not lists of objects.
# Add pasword parameter for further validation

def add_teacher(name, speciality,password):
    """Adds a teacher dictionary to the data store."""
    # TODO: Get the next teacher ID from app_data['next_teacher_id'].
    teacher_id = app_data['next_teacher_id']
    # TODO: Create a new teacher dictionary with 'id', 'name', and 'speciality' and 'password' keys.
    new_teacher = {"id": teacher_id, "name": name, "speciality": speciality,"password":password}
    # TODO: Append the new dictionary to the app_data['teachers'] list.
    app_data['teachers'].append(new_teacher)
    # TODO: Increment the 'next_teacher_id' in app_data.
    app_data['next_teacher_id'] += 1
    print(f"Core: Teacher '{name}' added.")

# -----new function built----
def add_student(name,instrument,password):
    student_id=app_data['next_student_id']
    new_student={"id":student_id,"name":name,"instrument":instrument,"password":password}
    app_data['students'].append(new_student)
    app_data['next_student_id']+=1
    print(f"Core: Student '{name}' added.")


def update_teacher(teacher_id,password, **fields):           # **fields means can put multiple default arguments 
    """Finds a teacher by ID and updates their data with provided fields."""
    # TODO: Loop through the app_data['teachers'] list.
    for teacher in app_data['teachers']:
        # TODO: If a teacher's 'id' matches teacher_id:
        if teacher['id'] == teacher_id and teacher['password'] == password:
            # Use the .update() method on the teacher dictionary to apply the 'fields'.
            teacher.update(fields)
            print(f"Teacher {teacher_id} updated.")
            return
    print(f"Error: Teacher with ID {teacher_id} not found.")
# 
def update_student(student_id,password,**fields):
    for student in app_data['students']:
        if student['id'] == student_id and student['password'] == password:
            student.update(fields)
            print(f"Student {student_id} updated.")
            return
    print(f"Error: Student with ID {student_id} not found.")



def remove_student(student_id):
    """Removes a student from the data store."""
    for student in app_data['students']:
        if student['id'] == student_id:
            app_data['students'] = [s for s in app_data['students'] if s['id'] != student_id]
            print(f"Student {student_id} removed.")
            return 
    print(f"Error: Student with ID {student_id} not found.")
    # TODO: Find the student dictionary in app_data['students'] with the matching ID.
    # If found, use the .remove() method on the list to delete it.
    # A list comprehension is a clean way to do this:
    # app_data['students'] = [s for s in app_data['students'] if s['id'] != student_id]
    
# TODO: Implement remove_teacher() and update_student() using the patterns above.
def remove_teacher(teacher_id):
    """Removes a teachers from the data store."""
    for teacher in app_data['teachers']:
        if teacher['id'] == teacher_id:
            app_data['teachers'] = [s for s in app_data['teachers'] if s['id'] != teacher_id]
            print(f"Teacher {teacher_id} removed.")
            return 
    print(f"Error: Teacher with ID {teacher_id} not found.")