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
