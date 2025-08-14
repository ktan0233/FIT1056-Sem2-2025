# pst2_main.py - The Persistent Application

import json
import datetime
#------initial test data loaded
DATA_FILE = "msms.json"
app_data = {
    "students": [
        {
            "id": 1,
            "name": "Alice Tan",
            "password": "alice123",
            "instrument": ["Piano", "Violin"]
        },
        {
            "id": 2,
            "name": "Bob Lee",
            "password": "bobpass",
            "instrument": ["Guitar"]
        }
    ],
    "teachers": [
        {
            "id": 1,
            "name": "Mr John",
            "password": "john123",
            "speciality": ["Piano", "Theory"]
        },
        {
            "id": 2,
            "name": "Ms Sarah",
            "password": "sarahpass",
            "speciality": ["Guitar", "Composition"]
        }
    ],
    "attendance": [
        {
            "student_id": 1,
            "course_id": "C001",
            "check_in": "2025-08-14T10:00:00",
            "check_out": "2025-08-14T11:00:00"
        },
        {
            "student_id": 2,
            "course_id": "C002",
            "check_in": "2025-08-14T12:00:00",
            "check_out": None
        }
    ],
    "courses": [
        {
            "id": "C001",
            "name": "Piano Level 1",
            "teacher_id": 1
        },
        {
            "id": "C002",
            "name": "Guitar Level 1",
            "teacher_id": 2
        }
    ],
    "next_student_id": 3,
    "next_teacher_id": 3,
}
 # This global dictionary will hold ALL our data.   
#---- modification----
# In my opinion, data saved and data loaded hould have a format, To:
#  increase readability,and prevent error
# Thus, i use a required keys and build a function

required_keys = {
    "students": list,    #--note that list can consist a list of dictionaries too
    "teachers": list,
    "attendance": list,
    "courses":list,
    "next_student_id": int,
    "next_teacher_id": int
}
#----Check data
def validate_data(data):
    for key in required_keys:
        if key not in data:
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
                print("Error: Data format invalid. Resetting to default.")
                app_data = {
                        "students": [],
                        "teachers": [],
                        "attendance": [],
                        "courses":[],
                        "next_student_id": 1,
                        "next_teacher_id": 1
                    }

    except FileNotFoundError:
        print("Data file not found. Initializing with default structure.")
        # TODO: If the file doesn't exist, initialize 'app_data' with a default dictionary.
        # It should have keys like: "students", "teachers", "attendance", "next_student_id", "next_teacher_id".
        # The lists should be empty and the IDs should start at 1.
        app_data = {
            "students": [],
            "teachers": [],
            "attendance": [],
            "courses":[],
            "next_student_id": 1,
            "next_teacher_id": 1
        }

def save_data(path=DATA_FILE):
    global app_data
    """Saves all application data to a JSON file."""
    # TODO: Open the file at 'path' in write mode ('w').
    # Use json.dump() to write the global 'app_data' dictionary to the file.
    # Use the 'indent=4' argument in json.dump() to make the file readable.
    if validate_data(app_data):
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(app_data, f, indent=4)
        print("Data saved successfully.")
    else:
        print("Error: Data format invalid. Resetting to default.")
        app_data = {
                "students": [],
                "teachers": [],
                "attendance": [],
                "courses":[],
                "next_student_id": 1,
                "next_teacher_id": 1
            }
        with open(path, 'w', encoding='utf-8') as f:
            json.dump(app_data, f, indent=4)
        print("Default data saved to file.")




# --- Full CRUD for Core Data ---
# Note: We are now working with lists of dictionaries, not lists of objects.
# Add pasword parameter for further validation

def add_teacher(name,password,speciality=None):
    """Adds a teacher dictionary to the data store."""
    global app_data
    if speciality is None:
        speciality=[]
    # TODO: Get the next teacher ID from app_data['next_teacher_id'].
    teacher_id = app_data['next_teacher_id']
    # TODO: Create a new teacher dictionary with 'id', 'name', and 'speciality' and 'password' keys.
    new_teacher = {"id": teacher_id, "name": name, "speciality": speciality,"password":password}
    # TODO: Append the new dictionary to the app_data['teachers'] list.
    app_data['teachers'].append(new_teacher)
    # TODO: Increment the 'next_teacher_id' in app_data.
    app_data['next_teacher_id'] += 1
    print(f"Core: Teacher '{name}' added.")
    print(f"New teacher info: Name:{new_teacher['name']}   ID:{new_teacher['id']}  Speciality(s): {new_teacher['speciality']} Password: {new_teacher['password']} ")

# -----new function built----
def add_student(name,password,instrument=None):
    global app_data
    if instrument is None:
        instrument=[]
    student_id=app_data['next_student_id']
    new_student={"id":student_id,"name":name,"instrument":instrument,"password":password}
    app_data['students'].append(new_student)
    app_data['next_student_id']+=1
    print(f"Core: Student '{name}' added.")
    print(f"New student info: Name:{new_student['name']}   ID:{new_student['id']}  Instrument(s): {new_student['instrument']} Password: {new_student['password']} ")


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



def remove_student(student_id,password):
    """Removes a student from the data store."""
    global app_data
    for student in app_data['students']:
        if student['id'] == student_id and student['password'] == password:
            app_data['students'] = [s for s in app_data['students'] if s['id'] != student_id]
            app_data['next_student_id']-=1
            print(f"Student {student_id} removed.")
            return 
    print(f"Error: Student with ID {student_id} not found.")
    # TODO: Find the student dictionary in app_data['students'] with the matching ID.
    # If found, use the .remove() method on the list to delete it.
    # A list comprehension is a clean way to do this:
    # app_data['students'] = [s for s in app_data['students'] if s['id'] != student_id]
    
# TODO: Implement remove_teacher() and update_student() using the patterns above.
def remove_teacher(teacher_id,password):
    global app_data
    """Removes a teachers from the data store."""
    for teacher in app_data['teachers']:
        if teacher['id'] == teacher_id and teacher['password'] == password:
            app_data['teachers'] = [t for t in app_data['teachers'] if t['id'] != teacher_id]
            app_data['next_teacher_id']-=1
            print(f"Teacher {teacher_id} removed.")
            return 
    print(f"Error: Teacher with ID {teacher_id} not found.")



#-----New function added------
#--1. searching function :listing ,searching and attendance viewing 
#--2. login and authentication 
#--3. building a student menu and teacher menu and include all their function, increase readability



# --- New Receptionist Features ---
def check_in(student_id, course_id, timestamp=None):
    """Records a student's attendance for a course."""
    if timestamp is None:
        # TODO: Get the current time as a string using datetime.datetime.now().isoformat()
        timestamp = datetime.datetime.now().isoformat()
    
    # TODO: Create a check-in record dictionary.
    # It should contain 'student_id', 'course_id', and 'timestamp'.
    check_in_record = {
        "student_id": student_id,
        "course_id": course_id,
        "check_in_time": timestamp,
        "check_out_time":None
        }
    # TODO: Append this new record to the app_data['attendance'] list.
    app_data['attendance'].append(check_in_record)
    print(f"Receptionist: Student {student_id} checked into {course_id}.")

#--check out function 
def check_out(student_id, course_id, timestamp=None):
    """Records a student's attendance for a course."""
    if timestamp is None:
        # TODO: Get the current time as a string using datetime.datetime.now().isoformat()
        timestamp = datetime.datetime.now().isoformat()
    for record in app_data['attendance']:
        if (record["check_out_time"] == None and record["course_id"]==course_id and record['student_id'] == student_id):
                record['check_out_time']=timestamp
                print(f"Receptionist: Student {student_id} checked out from {course_id}.")
                return
        
    print(f"student{student_id} does not check into course{course_id} , or has already checked out.")

#--viewing attendance list function
def check_attendance(student_id,password):
    student_record=[]           #create a empty list first , same as add_student function's concept 
    for student in app_data['students']:
        if student['id']==student_id and student['password'] == password:
            student_record=[record for record in app_data['attendance'] if record['student_id'] == student_id]
            if student_record:
                print(f"Student{student_id} attendance are listed below: \n")
                for r in student_record:
                    print(r)
            else:
                print(f"No attendance record found for student{student_id}")
            return
    print(f"Student{student_id}'s id does not match password, please try again.")


def print_student_card(student_id):
    """Creates a text file badge for a student."""
    # TODO: Find the student dictionary in app_data['students'].
    student_to_print = None
    for s in app_data['students']:
        if s['id'] == student_id:
            student_to_print = s
            break
    
    if student_to_print:
        # TODO: Create a filename, e.g., f"{student_id}_card.txt".
        filename = f"{student_id}_card.txt"
        # TODO: Open the file in write mode ('w').
        with open(filename, 'w') as f:
            # Write the student's details to the file in a nice format.
            f.write("========================\n")
            f.write(f"  MUSIC SCHOOL ID BADGE\n")
            f.write("========================\n")
            f.write(f"ID: {student_to_print['id']}\n")
            f.write(f"Name: {student_to_print['name']}\n")
            f.write(f"Enrolled In: {', '.join(student_to_print.get('instrument', []))}\n")
        print(f"Printed student card to {filename}.")
    else:
        print(f"Error: Could not print card, student {student_id} not found.")



#--Additional function
#--listing function
def list_student():
    print("All students is listed below: \n")
    for student in app_data['students']:
        print(f"ID: {student['id']}, Name:{student['name']}, Instrument enrolled: {student['instrument']}\n")

def list_teacher(): 
    print("All teachers is listed below:\n")
    for teacher in app_data['teachers']:
        print(f"ID: {teacher['id']}, Name:{teacher['name']}, Speciality: {teacher['speciality']}\n")



def find_student(id):
    print(f"\n--- Finding Students matching '{id}' ---")
    for student in app_data["students"]:
        if (id==student['id']):
            print(f"Student found: Name: {student['name']}, ID:{student['id']}, Instrument enrolled: {student['instrument']}")
            return student       
        
    print("Student Not Found.....\n")
    return None

def find_teacher(id):
    print(f"\n--- Finding Teachers matching '{id}' ---")
    for teacher in app_data["teachers"]:
        if (id==teacher['id']):
            print(f"Teacher found: Name: {teacher['name']}, ID:{teacher['id']}, Speciality: {teacher['speciality']}")
            return teacher
             
    print("Teacher Not Found...... \n")
    return None



#---login authentication
def student_login(student_id,password):
    student=find_student(student_id)
    if student and student['password']==password:
        print(f"Student \n Name:{student['name']} ID: {student['id']} ")
        print("------Login Complete------" )
        return student
    else:
        print("Error. Unable to login, please check your info.")
        return None
    


def teacher_login(teacher_id,password):
    teacher=find_teacher(teacher_id)
    if teacher and teacher['password']==password:
        print(f"Teacher \n Name:{teacher['name']}    ID:{teacher['id']} ")
        print("------Login Complete------" )
        return teacher
    else:
        print("Error. Unable to login, please check your info.")
        return None
    


#-----Create menu to visualize functions for student and teacher 
def student_menu():
    while True:    # auto run this menu 
        print("======Student Menu======")
        print("1. Registration")
        print("2. Update Info ")
        print("3. Upload Attendance")
        print("4. Print Student Card")
        print("5. Quit School ")
        print("6. Return main menu")


        choice=input("Please select any option : ")
        if choice=='1':
                print("Hi, Welcome to MSMS!! \n Please enter your personal detail for registration: \n")
                name=input("Name:\n")
                new_instrument=input("Instrument(s):\n")
                password=input("Create a password:\n")
                new_name=name.strip().title()               #standadize format
                instrument=new_instrument.title().split()
                add_student(new_name,password,instrument)
                print("Registration completed!! Going back to menu...")
                return
 


        elif choice=='2':
            student_id=int(input("Please enter your student id: "))
            password=input("Please enter your password: ")
            student=student_login(student_id,password)
            if student is not None:
                print("Please select: ")
                print("1. Edit instrument(s) ")
                print("2. Change password ")
                print("3. Both")
                print("q. Quit")


                select=input("Enter number here: ")
                if select== '1':
                    print("Please enter your new instrument(s) below(Split with space, no need comma):\n")
                    l=input("")
                    fields={"instrument":l.split()}     #if only edit instrument ,fields just write key instrument 
                    update_student(student_id,password,**fields)    #note that in this update, I use back old password instead of new password, since new pwd cannot access this update function.
                    return
                elif select== '2':
                    print("Please type your new password:\n")
                    new_password=input("")
                    fields={'password':new_password}
                    update_student(student_id,password,**fields)
                    return
                elif select =='3':          #combine both
                    print("Please enter your new instrument(s) below:\n")
                    l=input("")
                    list1=l.split()
                    print("Please type your new password:\n")
                    new_password=input("")
                    fields={'instrument':list1,'password':new_password}
                    update_student(student_id,password,**fields)
                    return
                elif select =='q':
                    print("Returning to main menu...")
                    return 
                else:
                    print("Invalid choice.")
                    return


        elif choice =='3':
            student_id=int(input("Please enter your student id: "))
            password=input("Please enter your password: ")
            student=student_login(student_id,password)
            if student is not None:
                print("Please select: \n")
                print("1. Check in")
                print("2. Check out")
                print("3. View attendance")
                print("q. Quit")
                    
                    
                option=input("")
                if option =='1':
                    course_id=input("Please enter your course id:")
                    check_in(student_id, course_id, timestamp=None)
                    return
                elif option=='2':
                    course_id=input("Please enter your course id:")
                    check_out(student_id, course_id, timestamp=None)
                    return
                elif option =='3':
                    check_attendance(student['id'],student["password"])
                    return
                elif option =='q':
                    print("Goodbye")
                    return
                else:
                    print("Invalid option")
                    return


        elif choice =='4':
            student_id=int(input("Please enter your student id: "))
            password=input("Please enter your password: ")
            student=student_login(student_id,password)
            if student is not None:
                print_student_card(student_id)
                return
            else:
                print("Login fail, please try again. ")


        elif choice =='5':
            student_id=int(input("Please enter your student id: "))
            password=input("Please enter your password: ")
            student =student_login(student_id,password)
            if student is not None:
                print("You sure you want to continue? [y/n]")
                answer=input("").lower()
                if answer == 'y':
                    remove_student(student_id,password)
                    print("Hope to see you again!")
                    return
                elif answer=='n':
                    print("Good choice!")
                    continue
                else:
                    print("Invalid answer.")
        elif choice== '6':
                print("Returning to main menu...")
                return
        else: 
                print("Invalid choice.")


def teacher_menu():         
    while True:    #keep looping

        print("======Teacher Menu======")
        print("1. Registration")
        print("2. Update Info ")
        print("3. Resign")
        print("4. Return main menu")
    

        choice=input("Please select any option : ")
        if choice =='1':
            print("Hi, Welcome to MSMS!! \n Please enter your personal detail for registration: \n")
            name=input("Name:\n")
            new_speciality=input("speciality:\n")
            password=input("Create a password:\n")
            new_name=name.strip().title()
            speciality=new_speciality.title().split()
            add_teacher(new_name,password,speciality)
            print("Registration completed!! Going back to menu...")
            return          #return to main()
            

        elif choice=='2':
            teacher_id=int(input("Please enter your teacher id: "))
            password=input("Please enter your password: ")
            teacher=teacher_login(teacher_id,password)
            if teacher is not None:
                print("Please select: ")
                print("1. Edit speciality ")
                print("2. Change password ")
                print("3. Both")
                print("q. Quit")


                select=input("Enter number here: ")
                if select== '1':
                    print("Please enter your new speciality below:\n")
                    l=input("")
                    fields={'speciality':l.split()}
                    update_teacher(teacher_id,password,**fields)
                    return
                elif select== '2':
                    print("Please type your new password:\n")
                    new_password=input("")
                    old_password=password
                    fields={'password':new_password}
                    update_teacher(teacher_id,old_password,**fields)
                    return
                elif select =='3':
                    print("Please enter your new speciality(s) below (Split with space, no need comma):\n")
                    l=input("")
                    list1=l.split()
                    print("Please type your new password:\n")
                    new_password=input("")
                    fields={'speciality': list1,'password':new_password}
                    update_teacher(teacher_id,new_password,**fields)
                    return
                elif select =='q':
                    print("Goodbye")
                    return
                else:
                    print("Invalid choice.")
        elif choice =='3':
            teacher_id=int(input("Please enter your teacher id: "))
            password=input("Please enter your password: ")
            teacher=teacher_login(teacher_id,password)
            if teacher is not None:          
                print("You sure you want to continue? [y/n]")
                answer=input("").lower()
                if answer == 'y':
                    remove_teacher(teacher_id)
                    print("Thanks for your contribution for this school!")
                    break
                elif answer=='n':
                    print("Welcome back!")
                    continue
                else:
                    print("Invalid answer.")
        elif choice=='4':
            print("Returning to main menu...")
            return
        else:
            print("Invalid choice.")




# --- Main Application Loop ---
def main():
    """Main function to run the MSMS application."""
    load_data() # Load all data from file at startup.

    while True:
        print("\n===== MSMS v2 (Persistent) =====")
        print("1. Student ")
        print("2. Teacher")
        print("3. Searching engine")
        print("q. Quit and Save")
        
        choice = input("Enter your choice: ")
        
        made_change = False # A flag to track if we need to save
        if choice == '1':
            student_menu()
            made_change = True
        elif choice == '2':
           teacher_menu()
           made_change=True
        elif choice == '3':
            search_id=int(input("Please enter the id you want to search:"))
            find_student(search_id)
            find_teacher(search_id)
        elif choice.lower() == 'q':
            print("Saving final changes and exiting.")
            break
        else:
            print("Invalid choice.")
            
        if made_change:
            save_data() # Save the data immediately after any change.

    save_data() # One final save on exit.

# --- Program Start ---
if __name__ == "__main__":
     main()                 #__name__ is a special built-in variable in Python. 
                             #Python sets __name__ automatically depending on how you run the script:    main()
