from app.user import User

class TeacherUser(User):
    """Represents a teacher."""
   
    # It should have an additional 'speciality' attribute in its __init__.
    def __init__(self, user_id, name, password, speciality):
        super().__init__(user_id, name,password)
        self.speciality = speciality
        self.teaching_course_ids=[]

    # ----CRUD function----
    def assign_course(self, *course_ids):
        for course_id in course_ids:
            if course_id not in self.teaching_course_ids:
                self.teaching_course_ids.append(course_id)
                print(f"Successfully assigned to course {course_id}")
            else:
                print(f"Already teaching in course {course_id}")
        return self.teaching_course_ids
    
    def remove_course(self,*course_ids):
        for course_id in course_ids:
            if course_id in self.teaching_course_ids:
                self.teaching_course_ids.remove(course_id)
                print(f"Successfully removed from course {course_id}")
            else:
                print(f"You are not teaching course {course_id}")
        return self.teaching_course_ids    

    def view_courses(self):
        """View all enrolled courses"""
        for course_ids in self.teaching_course_ids:
            print(f"Teaching courses: {course_ids}")

    def display_info(self):
        super().display_info()
        print("User type: Teacher")
        self.view_courses()
        
class Course:
    """Represents a single course offered by the school, linked to a teacher."""
    def __init__(self, course_id, name, instrument, teacher_id):
        self.id = course_id
        self.name = name
        self.instrument = instrument
        self.teacher_id = teacher_id
        self.enrolled_student_ids = []
        self.lessons = [] # This will hold lesson dictionaries

    # ----- CRUD for students class and teacher class ----- #
    def add_students(self,*student_ids):
        for student_id in student_ids:
            if student_id not in self.enrolled_student_ids:
                self.enrolled_student_ids.append(student_id)
                print(f"Student {student_id} successfully enrolled in course {self.name} ")
            else:
                print(f"Student {student_id} already enrolled in course {self.name}")
        return self.enrolled_student_ids

    def remove_students(self,*student_ids):
        for student_id in student_ids:
            if student_id in self.enrolled_student_ids:
                self.enrolled_student_ids.remove(student_id)
                print(f"Student {student_id} successfully removed from course {self.name} ")
            else:
                print(f"Student {student_id} not enrolling in course {self.name}")
        return self.enrolled_student_ids
    

    def add_lesson(self, **lesson_data):
        """Add a lesson to the course"""
        self.lessons.append(lesson_data)
        lesson_id = lesson_data.get("lesson_id", "Unnamed Lesson")
        print(f"Lesson ID '{lesson_id}' added to {self.name}")
    

    def view_students(self):
        """View all enrolled students"""
        if self.enrolled_student_ids:     # if enrolled student not None
            print(f"Students in {self.name}:")
            for student_id in self.enrolled_student_ids:
                print(f"  - Student ID: {student_id}")
        else:
            print(f"No students enrolled in {self.name}")


    def view_lessons(self):
        """View all lessons"""
        if self.lessons:
            print(f"Lessons in {self.name}:")
            for lesson in self.lessons:
                lesson_id = lesson.get("lesson_id", "N/A")
                day = lesson.get("day", "N/A")
                start_time = lesson.get("start_time", "N/A")
                room = lesson.get("room", "N/A")
                print(f"  - ID: {lesson_id} | Day: {day} | Time: {start_time} | Room: {room}")
        else:
            print(f"No lessons scheduled for {self.name}")

    def student_count(self):
        student_num=len(self.enrolled_student_ids )
        print(f"Number of students enrolled in course {self.name} is : {student_num}")
        return student_num
    

    def display_info(self):
        print(f"Course ID: {self.id}")
        print(f"Course Name: {self.name}")
        print(f"Instrument: {self.instrument}")
        print(f"Teacher ID: {self.teacher_id}")
        print(f"Enrolled Students: {len(self.enrolled_student_ids)}")
        print(f"Total Lessons: {len(self.lessons)}")