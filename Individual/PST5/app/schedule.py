import json
from app.student import StudentUser
from app.teacher import TeacherUser, Course
import datetime
import csv


class ScheduleManager:
    """The main controller for all business logic and data handling."""
    def __init__(self, data_path="data/msms.json"):
        self.data_path = data_path
        self.students = []
        self.teachers = []
        self.courses = []
        # Initialize the new attendance_log attribute as an empty list.
        self.attendance_log = []
        # ... (next_id counters) ...
        self.next_student_id = 3
        self.next_teacher_id = 3
        self.next_course_id = 104
        self._load_data()

    def _load_data(self):
        """Loads data from the JSON file and populates the object lists."""
        try:
            with open(self.data_path, 'r') as f:
                data = json.load(f)
                # Load students
                for student_data in data.get("students", []):
                    student = StudentUser(
                        student_data["id"], 
                        student_data["name"], 
                        student_data["password"]
                    )
                    student.enrolled_course_ids = student_data.get("enrolled_course_ids", [])
                    self.students.append(student)
                
                # Load teachers
                for teacher_data in data.get("teachers", []):
                    teacher = TeacherUser(
                        teacher_data["id"], 
                        teacher_data["name"], 
                        teacher_data["password"],
                        teacher_data["speciality"]
                    )
                    teacher.teaching_course_ids = teacher_data.get("teaching_course_ids", [])
                    self.teachers.append(teacher)
                
                # Load courses
                for course_data in data.get("courses", []):
                    course = Course(
                        course_data["id"],
                        course_data["name"],
                        course_data["instrument"],
                        course_data["teacher_id"]
                    )
                    course.enrolled_student_ids = course_data.get("enrolled_student_ids", [])
                    course.lessons = course_data.get("lessons", [])
                    self.courses.append(course)
                
                # Load attendance log
                self.attendance_log = data.get("attendance", [])
                
                # Update ID counters
                self._update_id_counters()
        except FileNotFoundError:
            print("Data file not found. Starting with a clean state.")
    
    def _update_id_counters(self):
        if self.students:
            self.next_student_id=(max(s.id for s in self.students))+1
        if self.teachers: 
            self.next_teacher_id=(max(s.id for s in self.teachers))+1
        if self.courses:        
            self.next_course_id=(max(s.id for s in self.courses))+1

        
    def _save_data(self):
        """Converts object lists back to dictionaries and saves to JSON."""
        data_to_save = {
            "students": [s.__dict__ for s in self.students], #__dict__ is not a dunder method, it is a method to create a dict with self.student keys
            "teachers": [t.__dict__ for t in self.teachers],
            "courses": [c.__dict__ for c in self.courses],
            "attendance": self.attendance_log,
            "next_student_id": self.next_student_id,
            "next_teacher_id": self.next_teacher_id,
            "next_course_id": self.next_course_id
        }
        
        with open(self.data_path, 'w') as f:
            json.dump(data_to_save, f, indent=4)

# ------Find ID method------ #
    def find_student_by_id(self, student_id):
        """Find a student by their ID"""
        for student in self.students:
            if student.id == student_id:
                return student
        return None
    
    def find_teacher_by_id(self, teacher_id):
        """Find a teacher by their ID"""
        for teacher in self.teachers:
            if teacher.id == teacher_id:
                return teacher
        return None
    
    def find_course_by_id(self, course_id):
        """Find a course by its ID"""
        for course in self.courses:
            if course.id == course_id:
                return course
        return None
    
#-----ADD METHODS-----#
    def add_student(self, name, password):
        student=StudentUser(self.next_student_id, name, password)
        self.next_student_id+=1
        self.students.append(student)
        self._save_data()
        print(f"Student {name} added successfully with ID {student.id}")
        return student

    def add_teacher(self, name, password, speciality):
        teacher = TeacherUser(self.next_teacher_id, name, password, speciality)
        self.teachers.append(teacher)
        self.next_teacher_id += 1
        self._save_data()
        print(f"Teacher {name} added successfully with ID {teacher.id}")
        return teacher

    def add_course(self, name, instrument, teacher_id):
        """Add a new course"""
        teacher = self.find_teacher_by_id(teacher_id)
        if not teacher:
            print("Error: Teacher not found")
            return None
        
        course = Course(self.next_course_id, name, instrument, teacher_id)
        self.courses.append(course)
        teacher.assign_course(course.id)
        self.next_course_id += 1
        self._save_data()
        print(f"Course {course.name} added successfully with ID {course.id}")
        return course
    

#--- check in check out -----#
    def check_in(self, student_id, course_id):
        """Records a student's attendance for a course after validation."""
        # This implementation remains the same, but it will now function correctly.
        student = self.find_student_by_id(student_id)
        course = self.find_course_by_id(course_id)
            
        if not student or not course:
            print("Error: Check-in failed. Invalid Student or Course ID.")
            return False
        if course_id not in student.enrolled_course_ids:
            print(f"Error: Student {student.name} is not enrolled in {course.name}")
            return False
                
        timestamp = datetime.datetime.now().isoformat()
        check_in_record = {"student_id": student_id, 
                           "course_id": course_id, 
                           "timestamp": timestamp,
                           "student_name":student.name,
                           "course_name":course.name,
                           "action": "check-in"}
            
        # This line will now work without causing an AttributeError.
        self.attendance_log.append(check_in_record)
        self._save_data() # This will now correctly save the attendance log.
        print(f"Success: Student {student.name} checked into {course.name}.")
        return True
    
    def check_out(self, student_id, course_id):
        """Records a student's attendance for a course after validation."""
        student = self.find_student_by_id(student_id)
        course = self.find_course_by_id(course_id)
            
        if not student or not course:
            print("Error: Check-out failed. Invalid Student or Course ID.")
            return False
        if course_id not in student.enrolled_course_ids:
            print(f"Error: Student {student.name} is not enrolled in {course.name}")
            return False
                
        timestamp = datetime.datetime.now().isoformat()
        check_out_record = {"student_id": student_id, 
                           "course_id": course_id, 
                           "timestamp": timestamp,
                           "student_name":student.name,
                           "course_name":course.name,
                           "action": "check-out"}
            
        # This line will now work without causing an AttributeError.
        self.attendance_log.append(check_out_record)
        self._save_data() # This will now correctly save the attendance log.
        print(f"Success: Student {student.name} checked out from {course.name}.")
        return True
    
# ---- Scheduled MAnager can view student teacher and course_id and attednance-----
    def view_students(self):
        if not self.students:
            print("No student found....")
            return None
        print("ALL STUDENT: \n")
        for student in self.students:
            print(f"Name: {student.name}   ID: {student.id}    Enrolled Courses ID ({len(student.enrolled_course_ids)}): {student.enrolled_course_ids}")
    def view_teachers(self):
        if not self.teachers:
            print("No teachers found")
            return
        
        print("All Teachers:\n")
        for teacher in self.teachers:
            print(f"  ID: {teacher.id}   Name: {teacher.name}    Speciality: {teacher.speciality}   Teaching {teacher.teaching_course_ids}")
    
    def view_all_courses(self):
        """Display all courses"""
        if not self.courses:
            print("No courses found")
            return
        
        print("All Courses:\n")
        for course in self.courses:
            teacher = self.find_teacher_by_id(course.teacher_id)
            teacher_name = teacher.name if teacher else "Unknown"
            print(f"  ID: {course.id}, Name: {course.name}, Teacher: {teacher_name}, Students: {len(course.enrolled_student_ids)}")
    
    
    def view_attednance(self, student_id=None):
        if not self.attendance_log:
            print("No attendance records found")
        print("All attendance log details: \n")    
        if student_id:
            student=self.find_student_by_id(student_id)
            if not student:
                print("Student not found...")
                return None
            student_records = [record for record in self.attendance_log if record["student_id"] == student_id]   
            if student_records:
                print(f"Student {student.id} attendance record: \n")
                for record in student_records:
                    print(f"Course: {record['course_name']}  Action: {record['action']}  Time: {record['timestamp']}")
            else:
                    print(f"No attendance records for {student.name}")

# ---- FINANCE METHODS -----#
    def record_payment(self, student_id, amount, method):
        """Adds a payment record to the finance log."""
        # Find the student to ensure they exist
        student = self.find_student_by_id(student_id)
        if not student:
            print(f"Error: Student with ID {student_id} not found.")
            return False
        
        # Create a payment dictionary with student_id, amount, method, and a timestamp
        payment_record = {
            "student_id": student_id,
            "student_name": student.name,
            "amount": amount,
            "method": method,
            "timestamp": datetime.datetime.now().isoformat()
        }
        # Append the record to self.finance_log and save the data
        self.finance_log.append(payment_record)
        self._save_data()
        print(f"Payment of {amount} for student {student.name} recorded.")
        return True

    def get_payment_history(self, student_id):
        """Returns a list of all payments for a given student."""
        # Use a list comprehension to filter self.finance_log
        # and return only the records that match the student_id
        return [p for p in self.finance_log if p['student_id'] == student_id]

    def export_report(self, kind, out_path):
        """Exports a log to a CSV file."""
        print(f"Exporting {kind} report to {out_path}...")
        # Use an if/elif block to select the correct data list based on 'kind'
        if kind == "finance":
            data_to_export = self.finance_log
            headers = ["student_id", "student_name", "amount", "method", "timestamp"]
        elif kind == "attendance":
            data_to_export = self.attendance_log
            headers = ["student_id", "student_name", "course_id", "course_name", "action", "timestamp"]
        else:
            print("Error: Unknown report type.")
            return False

        # Use Python's 'csv' module to write the data
        try:
            with open(out_path, 'w', newline='') as f:
                writer = csv.DictWriter(f, fieldnames=headers)
                writer.writeheader()
                writer.writerows(data_to_export)
            print(f"Report exported successfully to {out_path}")
            return True
        except Exception as e:
            print(f"Error exporting report: {e}")
            return False