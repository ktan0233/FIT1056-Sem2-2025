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
        "check-in time": timestamp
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
    if student_id in app_data['attendance']:
        if student_id["check-in time"] != None and student_id["course_id"]==course_id:
            check_out_record = {
                "student_id": student_id,
                "course_id": course_id,
                "check-out time": timestamp
            }
            # TODO: Append this new record to the app_data['attendance'] list.
            app_data['attendance'].append(check_out_record)
            print(f"Receptionist: Student {student_id} checked out from {course_id}.")
        else:
            print(f"student{student_id} does not check into course{course_id}. Please try again.")

#--viewing attendance list function
def check_attendance(student_id,password):
    for student in app_data['students']:
        if student['id']==student_id and student['password'] == password:
            print(f"student{student_id} attendance are all listed below: \n  {student['attendance']}")
        else:
            print(f"student ID does not matched with password. please try again.")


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
            f.write(f"Enrolled In: {', '.join(student_to_print.get('enrolled_in', []))}\n")
        print(f"Printed student card to {filename}.")
    else:
        print(f"Error: Could not print card, student {student_id} not found.")



#--Additional function
#--listing function
def list_student():
    for student in app_data['students']:
        print(f"All student are listed below: {student['id']},{student['name']},{student['instrument']}\n")

def list_teacher(): 
    for teacher in app_data['teachers']:
        print(f"All student are listed below: {teacher['id']},{teacher['name']},{teacher['speciality']}\n")


def find_student(term):
    print(f"\n--- Finding Students matching '{term}' ---")
    for student in app_data["students"]:
        if (term.lower()==student['name'].lower() )or (term==student[id]):
            print(f"Student found: Name: {student['name']}, ID:{student['id']}, Instrument enrolled: {student['instrument']}")
            return student       
        else: 
            print("Student Not Found. ")
        return None

def find_teacher(term):
    print(f"\n--- Finding Teachers matching '{term}' ---")
    for teacher in app_data["teachers"]:
        if (term.lower()==teacher['name'].lower() )or (term==teacher[id]):
            print(f"Teacher found: Name: {teacher['name']}, ID:{teacher['id']}, Speaciality: {teacher['instrument']}")
            return teacher
        else: 
            print("Teacher Not Found. ")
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
    print("======Student Menu======")
    print("1. Registration")
    print("2. Update Info ")
    print("3. Upload Attendence")
    print("4. Print Student Card")
    print("5. Quit School ")
    print("6. Return main menu")


    choice=input("Please select any option : ")
    if choice=='1':
        print("Hi, Welcome to MSMS!! \n Please enter your personal detail for registration: \n")
        name=input("Name:\n")
        new_instrument=input("Instrument(s):\n")
        password=input("Create a password:\n")
        new_name=name.strip().title()
        instrument=new_instrument.title().split()
        add_student(new_name,instrument,password)
        student_menu()


    elif choice=='2':
        student_id=int(input("Please enter your student id: "))
        password=input("Please enter your password: ")
        student_login(student_id,password)
        if not None:
            print("Please select: ")
            print("1. Edit instrument(s) ")
            print("2. Change password ")
            print("3. Both")
            print("q. Quit")


            select=input("Enter number here: ")
            if select== '1':
                print("Please enter your new instrument(s) below:\n")
                l=input("")
                list1=[(l.split())]
                for i in list1:
                    fields={"insturment added":i}
                    return fields
                update_student(student_id,password,**fields)
            elif select== '2':
                print("Please type your new password:\n")
                new_password=input("")
                update_student(student_id,new_password,**fields=None)
            elif select =='3':
                print("Please enter your new instrument(s) below:\n")
                l=input("")
                list1=l.split()
                fields={'instrument':list1}
                
                print("Please type your new password:\n")
                new_password=input("")
                update_student(student_id,new_password,**fields)
            elif select =='q':
                print("Goodbye")
                student_menu() 
            else:
                print("Invalid choice.")


    elif choice =='3':
        student_id=int(input("Please enter your student id: "))
        password=input("Please enter your password: ")
        student_login(student_id,password)
        print("Please select: \n")
        print("1. Check in")
        print("2. Check out")
        print("3. View attendance")
        print("q. Quit")
            
            
        option=input("")
        if option =='1':
            check_in(student_id, course_id, timestamp=None)
        elif option=='2':
            check_out(student_id, course_id, timestamp=None)
        elif option =='3':
            check_attendance(student_id,password)
        elif option =='q':
            print("Goodbye")
            student_menu()
        else:
            print("Invalid option")


    elif choice =='4':
        student_id=int(input("Please enter your student id: "))
        password=input("Please enter your password: ")
        student_login(student_id,password)
        print_student_card(student_id)


    elif choice =='5':
        student_id=int(input("Please enter your student id: "))
        password=input("Please enter your password: ")
        student_login(student_id,password)
        print("You sure you want to continue? [y/n]")
        answer=input("").lower()
        if answer == 'y':
            remove_student(student_id)
            print("Hope to see you again!")
        elif answer=='n':
            print("Good choice!")
        else:
            print("Invalid answer.")
    elif choice== '6':
        main()
    else: 
        print("Invalid choice.")


def teacher_menu():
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
        add_teacher(new_name,speciality,password)
        teacher_menu()

    elif choice=='2':
        teacher_id=int(input("Please enter your teacher id: "))
        password=input("Please enter your password: ")
        teacher_login(teacher_id,password)
        if not None:
            print("Please select: ")
            print("1. Edit speciality ")
            print("2. Change password ")
            print("3. Both")
            print("q. Quit")


            select=input("Enter number here: ")
            if select== '1':
                print("Please enter your new speciality below:\n")
                l=input("")
                list1=[(l.split())]
                for i in list1:
                    fields={"speciality added":i}
                    return fields
                update_teacher(teacher_id,password,**fields)
            elif select== '2':
                print("Please type your new password:\n")
                new_password=input("")
                update_teacher(teacher_id,new_password,**fields=None)
            elif select =='3':
                print("Please enter your new speciality(s) below:\n")
                l=input("")
                list1=l.split()
                fields={'speciality': list1}
                print("Please type your new password:\n")
                new_password=input("")
                update_teacher(teacher_id,new_password,**fields)
            elif select =='q':
                print("Goodbye")
                teacher_menu()
            else:
                print("Invalid choice.")
    elif choice =='3':
        teacher_id=int(input("Please enter your teacher id: "))
        password=input("Please enter your password: ")
        teacher_login(teacher_id,password)
        print("You sure you want to continue? [y/n]")
        answer=input("").lower()
        if answer == 'y':
            remove_teacher(teacher_id)
            print("Thanks for your contribution for this school!")
        elif answer=='n':
            print("Welcome back!")
            teacher_menu()
        else:
            print("Invalid answer.")


    
    


        



            





