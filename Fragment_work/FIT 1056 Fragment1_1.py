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
# --- In-Memory Databases ---
# TODO: Create the global data stores.
student_db = []
teacher_db = []
next_student_id = 1
next_teacher_id = 1

t1=Teacher(100,'tankaishi','piano')
print(t1.instrument_list)