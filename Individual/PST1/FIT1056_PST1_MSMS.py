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