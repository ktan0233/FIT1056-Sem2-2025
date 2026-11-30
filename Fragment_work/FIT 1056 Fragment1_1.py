# MSMS.py - The In-Memory Prototype

# --- Data Models ---
class Student:
    """A blueprint for student objects. Holds their info."""
    def __init__(self, student_id, name):
        self.id = student_id
        self.name = name
        # Initialize an empty list called 'enrolled_in' to store instituition names.
        self.enrolled_in = []
# create an function to store the instruments. 
    def enroll(self, instrument):
        """Add an instrument to the enrolled_in list."""
        if instrument not in self.enrolled_in:   #avoid repetition of same instrument
            self.enrolled_in.append(instrument)
            print(f"{self.name} enrolled in {instrument}.")
        else:
            print(f"{self.name} is already enrolled in {instrument}.")  
# once have a enroll function, can add a unenrolled function to the Class'Student'              
    def unenroll(self,instrument):
        if instrument in self.enrolled_in:
            self.enrolled_in.remove(instrument)
            print(f"{self.name} unenrolled from {instrument}.")
        else:
            print(f"{self.name} is no more enrolled in {instrument}.") 

class Teacher:
    """A modified version for teacher objects."""
    def __init__(self, teacher_id, name, speciality, instrument_list=None):    #add a instrument_list to show the list of instruments that a teacher teach
        # Assign all 4 parameters (teacher_id, name, speciality, instrement_list)
        self.id = teacher_id
        self.name = name
        self.speciality = speciality
        #use if statement to ensure when a teacher teach none, its a empty list
        if instrument_list is None:
            self.instrument_list=[]
        else:
            self.instrument_list=instrument_list
#  Teacher also can add instrument, or remove it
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
            print(f"{self.name} does not teaches {instrument} anymore.")

# --- In-Memory Databases ---
# TODO: Create the global data stores.
student_db = []
teacher_db = []
next_student_id = 1
next_teacher_id = 1



# A music school not just have studnt and teacher , also have staff and security, so i can add up management and also security guard
class ManagementStaff:
    def __init__(self, staff_id, name, role, email=None):
        self.id = staff_id
        self.name = name
        self.role = role  # e.g., "Administrator", "Receptionist"
        self.email = email

    def get_summary(self):
        return f"ID: {self.id}, Name: {self.name}, Role: {self.role}"
    

class Security:
    def __init__(self, security_id, name, shift, contact_number=None):
        self.id = security_id
        self.name = name
        self.shift = shift  # e.g., "Day", "Night"
        self.contact_number = contact_number

    def get_summary(self):
        return f"ID: {self.id}, Name: {self.name}, Shift: {self.shift}"


#also the database to store management staff and security guard

management_staff_db = []
security_staff_db = []
next_mstaff_id=1
next_sstaff_id=1