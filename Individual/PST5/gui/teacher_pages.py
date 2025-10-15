# gui/teacher_pages.py
import streamlit as st

def show_teacher_management_page(manager):
    """Renders all components for the teacher management page."""
    st.header("👨‍🏫 Teacher Management")

    # --- Search Section ---
    st.subheader("🔍 Find a Teacher")
    search_id = st.number_input("Enter Teacher ID", min_value=1, step=1, key="teacher_search")
    if st.button("Search Teacher"):
        teacher = manager.find_teacher_by_id(search_id)
        if teacher:
            st.success(f"Found: {teacher.name}")
            with st.expander("Teacher Details"):
                st.write(f"**ID:** {teacher.id}")
                st.write(f"**Name:** {teacher.name}")
                st.write(f"**Speciality:** {teacher.speciality}")
                st.write(f"**Teaching Courses:** {teacher.teaching_course_ids}")
        else:
            st.error("Teacher not found")

    st.divider()

    # --- Add New Teacher Section ---
    st.subheader("➕ Add New Teacher")
    with st.form("add_teacher_form"):
        teacher_name = st.text_input("Teacher Name")
        teacher_password = st.text_input("Password", type="password")
        teacher_speciality = st.selectbox("Speciality", ["Piano", "Guitar", "Violin", "Drums", "Flute", "Saxophone", "Other"])
        
        if teacher_speciality == "Other":
            teacher_speciality = st.text_input("Enter Speciality")
        
        submitted = st.form_submit_button("Add Teacher")
        
        if submitted:
            if teacher_name and teacher_password and teacher_speciality:
                new_teacher = manager.add_teacher(teacher_name, teacher_password, teacher_speciality)
                if new_teacher:
                    st.success(f"Successfully added teacher: {teacher_name} with ID: {new_teacher.id}")
                    st.balloons()
                else:
                    st.error("Failed to add teacher")
            else:
                st.warning("Please fill in all fields")

    st.divider()

    # --- Course Assignment Section ---
    st.subheader("📚 Course Assignment")
    
    if manager.teachers and manager.courses:
        col1, col2 = st.columns(2)
        
        with col1:
            st.write("**Assign to Course**")
            with st.form("assign_form"):
                teacher_options = {f"{t.name} (ID: {t.id})": t.id for t in manager.teachers}
                course_options = {f"{c.name} (ID: {c.id})": c.id for c in manager.courses}
                
                selected_teacher = st.selectbox("Select Teacher", teacher_options.keys(), key="assign_teacher")
                selected_course = st.selectbox("Select Course", course_options.keys(), key="assign_course")
                
                if st.form_submit_button("Assign"):
                    teacher_id = teacher_options[selected_teacher]
                    course_id = course_options[selected_course]
                    
                    teacher = manager.find_teacher_by_id(teacher_id)
                    
                    if teacher:
                        # Check if already assigned
                        if course_id in teacher.teaching_course_ids:
                            st.warning(f"{teacher.name} is already assigned to this course")
                        else:
                            teacher.assign_course(course_id)
                            manager._save_data()
                            st.success(f"Assigned {teacher.name} to course")
        
        with col2:
            st.write("**Remove from Course**")
            with st.form("remove_form"):
                selected_teacher_remove = st.selectbox("Select Teacher", teacher_options.keys(), key="remove_teacher")
                selected_course_remove = st.selectbox("Select Course", course_options.keys(), key="remove_course")
                
                if st.form_submit_button("Remove"):
                    teacher_id = teacher_options[selected_teacher_remove]
                    course_id = course_options[selected_course_remove]
                    
                    teacher = manager.find_teacher_by_id(teacher_id)
                    
                    if teacher:
                        # Check if teacher is assigned to this course
                        if course_id not in teacher.teaching_course_ids:
                            st.warning(f"{teacher.name} is not teaching this course")
                        else:
                            teacher.remove_course(course_id)
                            manager._save_data()
                            st.success(f"Removed {teacher.name} from course")

    st.divider()

    # --- View All Teachers ---
    st.subheader("👥 All Teachers")
    if st.button("Refresh Teacher List"):
        st.rerun()
    
    if manager.teachers:
        for teacher in manager.teachers:
            with st.expander(f"{teacher.name} (ID: {teacher.id}) - {teacher.speciality}"):
                st.write(f"**Password:** {teacher.password}")
                st.write(f"**Speciality:** {teacher.speciality}")
                st.write(f"**Teaching Courses:** {teacher.teaching_course_ids}")
                
                # Show course details
                if teacher.teaching_course_ids:
                    st.write("**Course Details:**")
                    for course_id in teacher.teaching_course_ids:
                        course = manager.find_course_by_id(course_id)
                        if course:
                            st.write(f"- {course.name} ({course.instrument}) - {len(course.enrolled_student_ids)} students")
                
                # Password management
                col1, col2 = st.columns(2)
                with col1:
                    new_password = st.text_input(f"New Password", key=f"teacher_pwd_{teacher.id}", type="password")
                    if st.button(f"Update Password", key=f"teacher_update_{teacher.id}"):
                        if new_password:
                            teacher.password = new_password
                            manager._save_data()
                            st.success("Password updated!")
                
                with col2:
                    # Quick course assignment
                    if manager.courses:
                        available_courses = [c for c in manager.courses if c.id not in teacher.teaching_course_ids]
                        if available_courses:
                            course_to_assign = st.selectbox(
                                "Quick Assign Course", 
                                [f"{c.name} (ID: {c.id})" for c in available_courses],
                                key=f"quick_assign_{teacher.id}"
                            )
                            if st.button(f"Assign Course", key=f"quick_btn_{teacher.id}"):
                                course_id = int(course_to_assign.split("ID: ")[1].split(")")[0])
                                teacher.assign_course(course_id)
                                manager._save_data()
                                st.success("Course assigned!")
                                st.rerun()
    else:
        st.write("No teachers found")