# --- Full CRUD for Core Data ---
# Note: We are now working with lists of dictionaries, not lists of objects.
# Add pasword parameter for further validation

def add_teacher(name, speciality,password):
    """Adds a teacher dictionary to the data store."""
    # TODO: Get the next teacher ID from app_data['next_teacher_id'].
    teacher_id = app_data['next_teacher_id']
    # TODO: Create a new teacher dictionary with 'id', 'name', and 'speciality' and 'password' keys.
    new_teacher = {"id": teacher_id, "name": name, "speciality": speciality,"password":password}
    # TODO: Append the new dictionary to the app_data['teachers'] list.
    app_data['teachers'].append(new_teacher)
    # TODO: Increment the 'next_teacher_id' in app_data.
    app_data['next_teacher_id'] += 1
    print(f"Core: Teacher '{name}' added.")

# -----new function built----
def add_student(name,instrument,password):
    student_id=app_data['next_student_id']
    new_student={"id":student_id,"name":name,"instrument":instrument,"password":password}
    app_data['students'].append(new_student)
    app_data['next_student_id']+=1
    print(f"Core: Student '{name}' added.")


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



def remove_student(student_id):
    """Removes a student from the data store."""
    for student in app_data['students']:
        if student['id'] == student_id:
            app_data['students'] = [s for s in app_data['students'] if s['id'] != student_id]
            print(f"Student {student_id} removed.")
            return 
    print(f"Error: Student with ID {student_id} not found.")
    # TODO: Find the student dictionary in app_data['students'] with the matching ID.
    # If found, use the .remove() method on the list to delete it.
    # A list comprehension is a clean way to do this:
    # app_data['students'] = [s for s in app_data['students'] if s['id'] != student_id]
    
# TODO: Implement remove_teacher() and update_student() using the patterns above.
def remove_teacher(teacher_id):
    """Removes a teachers from the data store."""
    for teacher in app_data['teachers']:
        if teacher['id'] == teacher_id:
            app_data['teachers'] = [s for s in app_data['teachers'] if s['id'] != teacher_id]
            print(f"Teacher {teacher_id} removed.")
            return 
    print(f"Error: Teacher with ID {teacher_id} not found.")

