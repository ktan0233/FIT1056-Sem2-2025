from app.user import User

class StudentUser(User):
    """Represents a student, inheriting from the base User class."""
    def __init__(self, user_id, name, password):
        # Call the parent class's __init__ method using super().
        super().__init__(user_id, name, password)
        # Initialize an empty list called 'enrolled_course_ids' to store the IDs of courses.
        self.enrolled_course_ids = []

# ===== CRUD course function ====== #
    def enroll_course(self,*course_ids):
        for course_id in course_ids: 
            if course_id not in self.enrolled_course_ids:
                self.enrolled_course_ids.append(course_id)
                print(f"Successfully enrolled in course {course_id}")
            else:
                print(f"Already enrolled in course {course_id}")
        return self.enrolled_course_ids
        
    def drop_course(self,*course_ids):  
        for course_id in course_ids:
            if course_id in self.enrolled_course_ids:
                self.enrolled_course_ids.remove(course_id)
                print(f"Successfully dropped from course {course_id}")
            else:
                print(f"You are not enrolled in course {course_id}")
        return self.enrolled_course_ids
    
# ---View Course function----#
    def view_courses(self):
        """View all enrolled courses"""
        for course_ids in self.enrolled_course_ids:
            print(f"Enrolled courses: {course_ids}")

    def display_info(self):
        super().display_info()
        print("User type: Student")
        self.view_courses()

        