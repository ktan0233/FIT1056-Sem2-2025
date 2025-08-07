# MSMS.py - The In-Memory Prototype

# --- Data Models ---
class Student:
    def __init__(self, student_id, name, password):
        self.id = student_id
        self.name = name
        self.password = password     #Add a password for every student, same as other classes
        self.enrolled_in = []       

    def check_password(self, pwd):   # to check the password correct or not
        return self.password == pwd

    def enroll(self, instrument):
        if instrument not in self.enrolled_in:
            self.enrolled_in.append(instrument)
            print(f"{self.name} enrolled in {instrument}.")
        else:
            print(f"{self.name} is already enrolled in {instrument}.")
#since students can be enrolled, they can also be unenrolled too
    def unenroll(self, instrument):
        if instrument in self.enrolled_in:
            self.enrolled_in.remove(instrument)
            print(f"{self.name} unenrolled from {instrument}.")
        else:
            print(f"{self.name} is not enrolled in {instrument}.")

class Teacher:    #added new attributes eg. password, instrument_list
    def __init__(self, teacher_id, name, speciality, password, instrument_list=None):    #initially instrument can be none, so use =None
        self.id = teacher_id
        self.name = name
        self.speciality = speciality
        self.password = password
        self.instrument_list = instrument_list if instrument_list else []  #only if instrument_list return true value, else instrument-list will be empty

    def check_password(self, pwd):
        return self.password == pwd
#add and remove instrument function just as students's
    def add_instrument(self, instrument):
        if instrument not in self.instrument_list:
            self.instrument_list.append(instrument)
            print(f"{instrument} added to {self.name}'s instrument list.")
        else:
            print(f"{self.name} already teaches {instrument}.")

    def remove_instrument(self, instrument):
        if instrument in self.instrument_list:
            self.instrument_list.remove(instrument)
            print(f"{instrument} removed from {self.name}'s instrument list.")
        else:
            print(f"{self.name} does not teach {instrument}.")


#---ADDITION OF NEW CLASS------
class ManagementStaff:    #ManagementStaff can generate report to view all db 
    def __init__(self, staff_id, name, role, password):
        self.id = staff_id
        self.name = name
        self.role = role
        self.password = password

    def check_password(self, pwd):
        return self.password == pwd

    def get_summary(self):   #print out summary 
        return f"ID: {self.id}, Name: {self.name}, Role: {self.role}"
    
    def view_full_report(self):         #access to database
        print("\n--- Full School Report ---")
        print(f"Management: {self.name} [{self.role}]")
        print(f"Students: {len(database['students'])}")
        print(f"Teachers: {len(database['teachers'])}")
        print(f"Security Staff: {len(database['security'])}")

class Security:     #security have night and day shift , and they have their login system themselves
    def __init__(self, security_id, name, shift, password):
        self.id = security_id
        self.name = name
        self.shift = shift
        self.password = password
        self.attendance_log =[]

    def log_attendance(self, StrDate):
        self.attendance_log.append(StrDate)
        print(f"{self.name} login at {StrDate}. ")

    def view_attendance(self):
        print(f"Check attendance for {self.name}: ")
        if len(self.attendance_log) == 0:
            print("  No attendance records found.")
        else:
            for date in self.attendance_log:            #use a for loop to show result line by line, easy to read
                print(f"{self.name} has logged in at {date}. ")
    
    def check_password(self, pwd):
        return self.password == pwd

    def get_summary(self):
        return f"ID: {self.id}, Name: {self.name}, Shift: {self.shift}"
    
    def update_shift(self, new_shift):              #change shift function available
        old_shift=self.shift
        self.shift=new_shift
        print(f"{self.name}'s shift updated from {old_shift} to {new_shift}. ")





# --- In-Memory Databases ---
# TODO: Create the global data stores.
student_db = []
teacher_db = []
next_student_id = 1
next_teacher_id = 1
management_staff_db = []
security_staff_db = []
next_mstaff_id=1
next_sstaff_id=1
# create a database using dictionary, in order to store all class db into one big database
database = {
    'students': student_db,
    'teachers': teacher_db,
    'security': security_staff_db,
    'management': management_staff_db
}
#-----part one done----


# --- Core Helper Functions ---
def add_teacher(name, speciality, password):
    """Creates a Teacher object and adds it to the database."""
    global next_teacher_id
    new_teacher = Teacher(next_teacher_id, name, speciality, password)
    teacher_db.append(new_teacher)          #teacher_db now has updated
    # Increment the next_teacher_id counter.
    next_teacher_id += 1
    print(f"Core: Teacher '{name}' added successfully.")


# add_staff and add_security--- same as function add_teacher
def add_security(name, shift, password):
    """Creates a Security object and adds it to the database."""
    global next_sstaff_id
    new_security = Security(next_sstaff_id, name, shift, password)
    security_staff_db.append(new_security)
    next_sstaff_id += 1
    print(f"Core: Security staff '{name}' added successfully.")


def add_management_staff(name, role,password):
    """Creates a ManagementStaff object and adds it to the database."""
    global next_mstaff_id
    new_staff = ManagementStaff(next_mstaff_id, name, role, password)
    management_staff_db.append(new_staff)
    next_mstaff_id += 1
    print(f"Core: Management staff '{name}' added successfully.")



# remove function
def remove_student(student_id):
    for student in student_db:
        if student.id == student_id:
            student_db.remove(student)
            print(f"Student ID {student_id} removed.")
            return
    print(f"Student ID {student_id} not found.")

def remove_teacher(teacher_id):
    for teacher in teacher_db:
        if teacher.id == teacher_id:
            teacher_db.remove(teacher)
            print(f"Teacher ID {teacher_id} removed.")
            return
    print(f"Teacher ID {teacher_id} not found.")

def remove_management_staff(staff_id):
    for staff in management_staff_db:
        if staff.id == staff_id:
            management_staff_db.remove(staff)
            print(f"Management staff ID {staff_id} removed.")
            return
    print(f"Management staff ID {staff_id} not found.")


def remove_security_staff(security_id):
    for guard in security_staff_db:
        if guard.id == security_id:
            security_staff_db.remove(guard)
            print(f"Security staff ID {security_id} removed.")
            return
    print(f"Security staff ID {security_id} not found.")


# List function:
def list_students():
    """Prints all students in the database."""
    print("\n--- Student List ---")
    if not student_db:
        print("No students in the system.")
        return
    # Loop through student_db. For each student, print their ID, name, and their enrolled_in list.
    for student in student_db:
        print(f"  ID: {student.id}, Name: {student.name}, Enrolled in: {student.enrolled_in}")

def list_teachers():
    """Prints all teachers in the database."""
    if not teacher_db:
        print("No teachers in the system.")
        return
    print("\n--- Teacher List ---")
    for teacher in teacher_db:
        print(f"  ID: {teacher.id}, Name: {teacher.name}, Speciality: {teacher.speciality}")


#list function for management and security
def list_management_staff():
    print("\n--- Management Staff List ---")
    if not management_staff_db:
        print("No management staff available.")
        return
    for staff in management_staff_db:
        print(staff.get_summary())

def list_security():
    print("\n--- Security Staff List ---")
    if not security_staff_db:
        print("No security staff available.")
        return
    for guard in security_staff_db:
        print(guard.get_summary())


#find functions:
def find_students(term):
    """Finds students by name."""
    print(f"\n--- Finding Students matching '{term}' ---")
    term = term.lower()
    result=[]  #create an empty list
     
    for student in student_db:   #first need to create a for loop to loop all student in student_db, then followed by a if loop to check whether term are name of student
            if term in student.name.lower():
                result.append(student)
    if len(result) == 0:    #if no result, len(result) must be 0, so we can say no result found
        print("No result found")
    else:
        for s in result:
            print(f"  ID: {s.id}, Name: {s.name}, Enrolled in: {s.enrolled_in}")


def find_teachers(term):    #just use the same concept with find_students function
    """Finds teachers by name or speciality."""
    print(f"\n--- Finding Teachers matching '{term}' ---")
    term = term.lower()
    results = []

    for teacher in teacher_db:
        if term in teacher.name.lower() or term in teacher.speciality.lower():
            results.append(teacher)

    if len(results)==0:
        print("No result found.")
    else:
        for t in results:
            print(f"  ID: {t.id}, Name: {t.name}, Speciality: {t.speciality}, Instruments: {t.instrument_list}")


#Add function find security and management staff too

def find_security(term):
    print(f"\n--- Finding Security Staff matching '{term}' ---")
    term = term.lower()
    result = []
    for g in security_staff_db:
        if term in g.name.lower():
            result.append(g)
    if len(result) == 0:
        print("No match found.")
    else:
        for g in result:
            print(f"  ID: {g.id}, Name: {g.name}, Shift: {g.shift}")


def find_management(term):
    """Find management staff by name only (classic loop style)."""
    print(f"\n--- Finding Management Staff matching '{term}' ---")
    term = term.lower()
    result = []
    for m in management_staff_db:
        if term in m.name.lower():
            result.append(m)
    if len(result) == 0:
        print("No match found.")
    else:
        for m in result:
            print(f"  ID: {m.id}, Name: {m.name}, Role: {m.role}")
#----part 2 done------




# --- Front Desk Functions ---
def find_student_by_id(student_id):
    """A new helper to find one student by their exact ID."""
    # Loop through student_db. If a student's ID matches student_id, return the student object.
    for student in student_db:
        if student.id == student_id:
            return student
    # If the loop finishes without finding a match, return None.
    return None

def front_desk_register(name, instrument, password):
    """High-level function to register a new student and enrol them."""
    global next_student_id

    # Normalize inputs first
    name = name.strip().title()
    instrument = instrument.strip().title()
    if not name or not instrument:
        print("Error: Name and instrument cannot be empty.")
        return None  # Explicitly return None on failure
    new_student = Student(next_student_id, name,password)
    student_db.append(new_student)
    next_student_id += 1

    # Enroll student in the instrument
    front_desk_enrol(new_student.id, instrument)

    print(f"Front Desk: Successfully registered '{name}' and enrolled them in '{instrument}'.")
    return new_student


def front_desk_enrol(student_id, instrument):
    """High-level function to enrol an existing student in a course."""
    # Use your new find_student_by_id() helper.
    student = find_student_by_id(student_id)
    # If the student is found, append the instrument to their 'enrolled_in' list.
    if student:
        student.enroll(instrument)
        print(f"Front Desk: Enrolled student {student_id} in '{instrument}'.")
    else:
        # If the student is not found, print an error message like "Error: Student ID not found."
        print(f"Error: Student ID {student_id} not found.")

def front_desk_lookup(term):
    """High-level function to search everything."""
    print(f"\n--- Performing lookup for '{term}' ---")
    find_students(term)
    find_teachers(term)
    find_management(term)
    find_security(term)

#------Login Authentication Functions-------
def student_login(student_id, password):
    student = find_student_by_id(student_id)
    if student and student.check_password(password):    #use the check_password function as assigned in class student
        print(f"Student login successful: {student.name}")
        return student
    else:
        print("Invalid student ID or password.")
        return None

def find_teacher_by_id(teacher_id):
    for teacher in teacher_db:
        if teacher.id == teacher_id:
            return teacher
    return None

def teacher_login(teacher_id, password):
    teacher = find_teacher_by_id(teacher_id)
    if teacher and teacher.check_password(password):
        print(f"Teacher login successful: {teacher.name}")
        return teacher
    else:
        print("Invalid teacher ID or password.")
        return None

def find_management_by_id(staff_id):
    for staff in management_staff_db:
        if staff.id == staff_id:
            return staff
    return None

def management_login(staff_id, password):
    staff = find_management_by_id(staff_id)
    if staff and staff.check_password(password):
        print(f"Management staff login successful: {staff.name}")
        return staff
    else:
        print("Invalid management staff ID or password.")
        return None

def find_security_by_id(security_id):
    for guard in security_staff_db:
        if guard.id == security_id:
            return guard
    return None

def security_login(security_id, password):
    guard = find_security_by_id(security_id)
    if guard and guard.check_password(password):
        print(f"Security staff login successful: {guard.name}")
        return guard
    else:
        print("Invalid security staff ID or password.")
        return None
# ----- Part 3 Done -----



 # --- Main Application ---
#----before enter into Main Application, need to create each menu for different class. 
# Else, student can access to different menu and change data, which will cause chaos.
# Start:
def student_menu(student):          
    while True:             #while havent log out , it will loop forever
        print(f"\n--- Welcome, {student.name} (Student) ---")
        print("1. View Enrolled Instruments")
        print("2. Logout")

        choice = input("Choice: ")

        if choice == '1':
            print(f"Enrolled in: {student.enrolled_in}")
        elif choice == '2':
            print("Logging out...")
            break           # in order to break the loop, use break function
        else:
            print("Invalid choice.")

# For teachers , they can view, edit instruments more function should be built
def teacher_menu(teacher):
    while True:
        print(f"\n--- Welcome, {teacher.name} (Teacher) ---")
        print("1. View Instruments")
        print("2. Add Instrument")
        print("3. Remove Instrument")
        print("4. Logout")

        choice = input("Choice: ")
        if choice == '1':
            print(f"Instruments: {teacher.instrument_list}")
        elif choice == '2':
            instrument = input("Instrument to add: ").title()  #first letter uppercase, other lowercase
            teacher.add_instrument(instrument)
        elif choice == '3':
            instrument = input("Instrument to remove: ").title()
            teacher.remove_instrument(instrument)
        elif choice == '4':
            print("Logging out...")
            break
        else:
            print("Invalid choice.")

# for management , it can view full report , also the self summary
def management_menu(staff):
    while True:
        print(f"\n--- Welcome, {staff.name} (Management) ---")
        print("1. View Summary")
        print("2. View Full Report")
        print("3. Logout")

        choice = input("Choice: ")

        if choice == '1':
            print(staff.get_summary())
        elif choice == '2':
            staff.view_full_report()
        elif choice == '3':
            print("Logging out...")
            break
        else:
            print("Invalid choice.")

# for security , they can only view their shift , dont have access to edit instruments
def security_menu(security_staff):
    """Menu for security staff after login."""
    while True:
        print(f"\n--- Security Menu for {security_staff.name} (ID: {security_staff.id}) ---")
        print("1. Log Attendance")
        print("2. View Attendance Records")
        print("3. View Shift")
        print("4. Update Shift")
        print("q. Logout")

        choice = input("Enter your choice: ")

        if choice == '1':
            date = input("Enter date/time for attendance log (e.g., '2025-08-06 08:00'): ")
            security_staff.log_attendance(date)
        elif choice == '2':
            security_staff.view_attendance()
        elif choice == '3':
            print(f"Current shift: {security_staff.shift}")
        elif choice == '4':
            new_shift = input("Enter new shift (e.g., 'Day', 'Night'): ")
            security_staff.update_shift(new_shift)
        elif choice.lower() == 'q':
            print("Logging out of security menu.")
            break
        else:
            print("Invalid choice. Please try again.")



def main():
    # Prepopulate data for testing (optional)
    add_teacher("Dr. Keys", "Piano", "key123")
    add_teacher("Ms. Fret", "Guitar", "fret123")
    add_teacher("Mr. Beat", "Drums", "beat456")
    add_teacher("Ms. Flute", "Flute", "flute789")

    add_management_staff("Alice", "Principal", "admin123")
    add_management_staff("Ben", "Vice Principal", "admin456")

    add_security("Bob", "Night", "bobpass")
    add_security("Charlie", "Day", "charliepass")

    front_desk_register("John Lennon", "Guitar", "john123")
    front_desk_register("Paul McCartney", "Bass", "paul123")
    front_desk_register("George Harrison", "Sitar", "george123")
    front_desk_register("Ringo Starr", "Drums", "ringo123")
    
    
    #-----Test Start------
    while True:
        print("\n===== MSMS Login Portal =====")
        print("0. Register New Student")
        print("1. Student Login")
        print("2. Teacher Login")
        print("3. Management Staff Login")
        print("4. Security Login")
        print("q. Quit")

        choice = input("Select your role: ")
        if choice == '0':
            name = input("Name: ")
            instrument = input("Instrument: ")
            password = input("Password: ")
            front_desk_register(name, instrument, password)

        elif choice == '1':
            student_id = int(input("Student ID: "))
            pwd = input("Password: ")
            student = student_login(student_id, pwd)
            if student:
                student_menu(student)

        elif choice == '2':
            teacher_id = int(input("Teacher ID: "))
            pwd = input("Password: ")
            teacher = teacher_login(teacher_id, pwd)
            if teacher:
                teacher_menu(teacher)

        elif choice == '3':
            staff_id = int(input("Management ID: "))
            pwd = input("Password: ")
            staff = management_login(staff_id, pwd)
            if staff:
                management_menu(staff)

        elif choice == '4':
            security_id = int(input("Security ID: "))
            pwd = input("Password: ")
            guard = security_login(security_id, pwd)
            if guard:
                security_menu(guard)

        elif choice.lower() == 'q':
            print("Goodbye!")
            break
        else:
            print("Invalid input. Try again.")

# --- Program Start ---
if __name__ == "__main__":
    main()