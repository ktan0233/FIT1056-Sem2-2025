# main.py - The View Layer
from app.schedule import ScheduleManager
def login(manager):
    """Simple login validation"""
    print("===== MSMS Login =====")
    user_id = input("Enter User ID: ")
    password = input("Enter Password: ")
    user_id = int(user_id)
    student = manager.find_student_by_id(user_id)
    if student and student.check_password(password):
        print(f"Welcome {student.name}!")
        return True
    
    teacher = manager.find_teacher_by_id(user_id)
    if teacher and teacher.check_password(password):
        print(f"Welcome {teacher.name}!")
        return True

    print("Wrong password")
    return False

def front_desk_daily_roster(manager, day):
    """Displays a pretty table of all lessons on a given day."""
    print(f"\n--- Daily Roster for {day} ---")
    print(f"{'Course':<20} {'Teacher':<15} {'Lesson ID':<10} {'Time':<8} {'Room':<8} {'Students':<8}")   # formatting
    print("-" * 75)
    
    lessons_found = False
    for course in manager.courses:
        for lesson in course.lessons:
            if day == lesson["day"]:
                lessons_found = True
                # Get teacher name
                teacher = manager.find_teacher_by_id(course.teacher_id)
                teacher_name = teacher.name if teacher else "Unknown"
                
                # Print directly
                print(f"{course.name:<20} {teacher_name:<15} {lesson['lesson_id']:<10} {lesson['start_time']:<8} {lesson['room']:<8} {len(course.enrolled_student_ids):<8}")
    
    if not lessons_found:
        print(f"No lessons scheduled for {day}")
            
    
    
    

def switch_course(manager, student_id, from_course_id, to_course_id):
    student=manager.find_student_by_id(student_id)
    from_course=manager.find_course_by_id(from_course_id)
    to_course=manager.find_course_by_id(to_course_id)
    if not student:
        print("Error: Student not found.")
        return False
    if not from_course or not to_course:
        print("Error: One or both courses not found.")
        return False
    if from_course_id not in student.enrolled_course_ids:
        print(f"Error: Student {student.name} is not enrolled in {from_course.name}.")
        return False
    
        # Remove from old course
    if student_id in from_course.enrolled_student_ids:
        from_course.enrolled_student_ids.remove(student_id)
    if from_course_id in student.enrolled_course_ids:
        student.enrolled_course_ids.remove(from_course_id)

    # Add to new course
    if student_id not in to_course.enrolled_student_ids:
        to_course.enrolled_student_ids.append(student_id)
    if to_course_id not in student.enrolled_course_ids:
        student.enrolled_course_ids.append(to_course_id)

    # Save
    manager._save_data()
    print(f"Success: {student.name} switched from {from_course.name} to {to_course.name}.")
    return True


def main():
    """Main function to run the MSMS application."""
    manager = ScheduleManager() # Create ONE instance of the application brain.
    
    if not login(manager):
        print("Access deniend!!")
        return False
    

    while True:
        print("\n===== MSMS v3 (Object-Oriented) =====")
        print("1. View daily roster")
        print("2. Switch student course")
        print("3. View all students")
        print("4. View all courses")
        print("5. View all teachers")
        print("6. Student check-in/check-out")
        print("7. Add student")
        print("8. Add teacher")
        print("9. Add course")
        print("q. Quit")
        choice = input("Enter choice: ")
        if choice == '1':
            day = input("Enter day (e.g., Monday): ")
            front_desk_daily_roster(manager, day)
        elif choice == '2':
            try:
                student_id=int(input("Please enter your student ID: "))
                from_course_id=int(input("Please enter the course id you want to remove: "))
                to_course_id=int(input("Please enter the course id you want to enroll in: "))
                switch_course(manager, student_id, from_course_id, to_course_id)
            except ValueError:
                print("Please enter valid numbers")    
        elif choice == '3':
            manager.view_students()
        elif choice == '4':
            manager.view_all_courses()
        elif choice == '5':
            manager.view_teachers()    
        elif choice == '6':
            try:
                answer=input("Please choose check-in (i) or check-out (o):")
                if answer.lower() == 'i':
                    student_id = int(input("Enter student ID: "))
                    course_id = int(input("Enter course ID: "))
                    manager.check_in(student_id, course_id)
                elif answer.lower() == 'o':
                    student_id = int(input("Enter student ID: "))
                    course_id = int(input("Enter course ID: "))
                    manager.check_out(student_id, course_id)    
            except ValueError:
                print("Please enter valid numbers")
        elif choice == '7':
            name=input("Please enter your name: ")
            password=input("Please enter your password: ")
            student=manager.add_student(name, password)
            enroll_choice=input("Do you want to enroll course right now? (y/n): ")
            if enroll_choice.lower() == 'y':
                course_ids = input("Enter course IDs separated by commas: ")
                try:
                    for course_id in course_ids.split(','):
                        course_id = int(course_id.strip())
                        course = manager.find_course_by_id(course_id)
                        if course:
                            student.enroll_course(course_id)
                            course.add_students(student.id)
                        else:
                            print(f"Course ID {course_id} not found")
                    manager._save_data()
                except ValueError:
                    print("Please enter a valid numbers.")   

        elif choice == '8':
            name = input("Enter teacher name: ")
            password = input("Enter teacher password: ")
            speciality = input("Enter teacher speciality: ")
            teacher = manager.add_teacher(name, password, speciality)

            # Optional course assignment
            assign_choice = input("Assign this teacher to courses now? (y/n): ")
            if assign_choice.lower() == 'y':
                try:
                    course_ids = input("Enter course IDs separated by commas: ")
                    for cid in course_ids.split(","):
                        cid = int(cid.strip())
                        course = manager.find_course_by_id(cid)
                        if course:
                            teacher.assign_course(cid)
                            course.teacher_id = teacher.id
                        else:
                            print(f"Course ID {cid} not found")
                    manager._save_data()
                except ValueError:
                    print("Invalid course ID entered.") 

        elif choice == '9':
            name = input("Enter course name: ")
            instrument = input("Enter instrument: ")
            try:
                teacher_id = int(input("Enter teacher ID: "))
                course = manager.add_course(name, instrument, teacher_id)

                # Optional: enroll students into this new course
                enroll_choice = input("Enroll students into this new course now? (y/n): ")
                if enroll_choice.lower() == 'y' and course:
                    try:
                        student_ids = input("Enter student IDs separated by commas: ")
                        for sid in student_ids.split(","):
                            sid = int(sid.strip())
                            student = manager.find_student_by_id(sid)
                            if student:
                                student.enroll_course(course.id)
                                course.add_students(sid)
                            else:
                                print(f"Student ID {sid} not found")
                        manager._save_data()
                    except ValueError:
                        print("Invalid student ID entered.")
            except ValueError:
                print("Teacher ID must be a number")

        elif choice.lower() == 'q':
            print("Bye Bye")
            break
                
if __name__ == "__main__":
    main()