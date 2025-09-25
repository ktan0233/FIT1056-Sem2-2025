# # gui/student_pages.py
# import streamlit as st

# def show_student_management_page(manager):
#     """Renders all components for the student management page."""
#     st.header("Student Management")

#     # --- Search Section (remains the same) ---
#     st.subheader("Find a Student")
#     # ...

#     # --- Registration Section (now works correctly) ---
#     st.subheader("Register New Student")
#     with st.form("registration_form"):
#         reg_name = st.text_input("New Student Name")
#         reg_instrument = st.text_input("First Instrument")
#         submitted = st.form_submit_button("Register Student")
        
#         if submitted:
#             # This call now works because we implemented the method in PST3.
#             # TODO: Add a check for blank name/instrument.
#             if reg_name and reg_instrument:
#                 new_student = manager.register_new_student(reg_name, reg_instrument)
#                 if new_student:
#                     st.success(f"Successfully registered {reg_name}!")
#                     # You can use st.balloons() for extra flair.
#                 else:
#                     st.error(f"Could not register student. A teacher for {reg_instrument} might not be available.")
#             else:
#                 st.warning("Please enter both a name and an instrument.")


# gui/student_pages.py
import streamlit as st

def show_student_management_page(manager):
    """Renders all components for the student management page."""
    st.header("👨‍🎓 Student Management")

    # --- Search Section ---
    st.subheader("🔍 Find a Student")
    search_id = st.number_input("Enter Student ID", min_value=1, step=1, key="student_search")
    if st.button("Search Student"):
        student = manager.find_student_by_id(search_id)
        if student:
            st.success(f"Found: {student.name}")
            with st.expander("Student Details"):
                st.write(f"**ID:** {student.id}")
                st.write(f"**Name:** {student.name}")
                st.write(f"**Enrolled Courses:** {student.enrolled_course_ids}")
        else:
            st.error("Student not found")

    st.divider()

    # --- Add New Student Section ---
    st.subheader("➕ Add New Student")
    with st.form("add_student_form"):
        student_name = st.text_input("Student Name")
        student_password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Add Student")
        
        if submitted:
            if student_name and student_password:
                new_student = manager.add_student(student_name, student_password)
                if new_student:
                    st.success(f"Successfully added student: {student_name} with ID: {new_student.id}")
                    st.balloons()
                else:
                    st.error("Failed to add student")
            else:
                st.warning("Please enter both name and password")

    st.divider()

    # --- Course Enrollment Section ---
    st.subheader("📚 Course Enrollment")
    
    if manager.students and manager.courses:
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Enroll in Course**")
            with st.form("enroll_form"):
                student_options = {f"{s.name} (ID: {s.id})": s.id for s in manager.students}
                course_options = {f"{c.name} (ID: {c.id})": c.id for c in manager.courses}
                
                selected_student = st.selectbox("Select Student", student_options.keys(), key="enroll_student")
                selected_course = st.selectbox("Select Course", course_options.keys(), key="enroll_course")
                
                if st.form_submit_button("Enroll"):
                    student_id = student_options[selected_student]
                    course_id = course_options[selected_course]
                    
                    student = manager.find_student_by_id(student_id)
                    course = manager.find_course_by_id(course_id)
                    
                    if student and course:
                        # Enroll student in course
                        student.enroll_course(course_id)
                        # Add student to course
                        course.add_students(student_id)
                        # Save data
                        manager._save_data()
                        st.success(f"Enrolled {student.name} in {course.name}")
        
        with col2:
            st.write("**Drop from Course**")
            with st.form("drop_form"):
                selected_student_drop = st.selectbox("Select Student", student_options.keys(), key="drop_student")
                selected_course_drop = st.selectbox("Select Course", course_options.keys(), key="drop_course")
                
                if st.form_submit_button("Drop"):
                    student_id = student_options[selected_student_drop]
                    course_id = course_options[selected_course_drop]
                    
                    student = manager.find_student_by_id(student_id)
                    course = manager.find_course_by_id(course_id)
                    
                    if student and course:
                        # Drop student from course
                        student.drop_course(course_id)
                        # Remove student from course
                        course.remove_students(student_id)
                        # Save data
                        manager._save_data()
                        st.success(f"Dropped {student.name} from {course.name}")

    st.divider()

    # --- View All Students ---
    st.subheader("👥 All Students")
    if st.button("Refresh Student List"):
        st.rerun()
    
    if manager.students:
        for student in manager.students:
            with st.expander(f"{student.name} (ID: {student.id})"):
                st.write(f"**Password:** {student.password}")
                st.write(f"**Enrolled Courses:** {student.enrolled_course_ids}")
                
                # Course enrollment management for individual student
                st.write("**Quick Actions:**")
                col1, col2 = st.columns(2)
                
                with col1:
                    if st.button(f"View Course Details", key=f"view_{student.id}"):
                        for course_id in student.enrolled_course_ids:
                            course = manager.find_course_by_id(course_id)
                            if course:
                                st.write(f"- {course.name} ({course.instrument})")
                
                with col2:
                    new_password = st.text_input(f"New Password", key=f"pwd_{student.id}", type="password")
                    if st.button(f"Update Password", key=f"update_{student.id}"):
                        if new_password:
                            student.password = new_password
                            manager._save_data()
                            st.success("Password updated!")
    else:
        st.write("No students found")