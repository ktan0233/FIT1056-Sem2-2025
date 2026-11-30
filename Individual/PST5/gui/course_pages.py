# gui/course_pages.py
import streamlit as st

def show_course_management_page(manager):
    """Renders all components for the course management page."""
    st.header("📚 Course Management")

    # --- Search Section ---
    st.subheader("🔍 Find a Course")
    search_id = st.number_input("Enter Course ID", min_value=1, step=1, key="course_search")
    if st.button("Search Course"):
        course = manager.find_course_by_id(search_id)
        if course:
            st.success(f"Found: {course.name}")
            with st.expander("Course Details"):
                st.write(f"**ID:** {course.id}")
                st.write(f"**Name:** {course.name}")
                st.write(f"**Instrument:** {course.instrument}")
                st.write(f"**Teacher ID:** {course.teacher_id}")
                st.write(f"**Enrolled Students:** {course.enrolled_student_ids}")
                st.write(f"**Number of Lessons:** {len(course.lessons)}")
        else:
            st.error("Course not found")

    st.divider()

    # --- Add New Course Section ---
    st.subheader("➕ Add New Course")
    with st.form("add_course_form"):
        course_name = st.text_input("Course Name")
        course_instrument = st.selectbox("Instrument", ["Piano", "Guitar", "Violin", "Drums", "Flute", "Saxophone", "Other"])
        
        if course_instrument == "Other":
            course_instrument = st.text_input("Enter Instrument")
        
        # Show available teachers
        if manager.teachers:
            teacher_options = {f"{t.name} (ID: {t.id}) - {t.speciality}": t.id for t in manager.teachers}
            selected_teacher = st.selectbox("Select Teacher", teacher_options.keys())
            teacher_id = teacher_options[selected_teacher]
        else:
            st.warning("No teachers available. Please add teachers first.")
            teacher_id = None
        
        submitted = st.form_submit_button("Add Course")
        
        if submitted:
            if course_name and course_instrument and teacher_id:
                new_course = manager.add_course(course_name, course_instrument, teacher_id)
                if new_course:
                    st.success(f"Successfully added course: {course_name} with ID: {new_course.id}")
                    st.balloons()
                else:
                    st.error("Failed to add course")
            else:
                st.warning("Please fill in all fields")

    st.divider()

    # --- Lesson Management Section ---
    st.subheader("🗓️ Lesson Management")
    
    if manager.courses:
        selected_course_name = st.selectbox(
            "Select Course for Lesson Management", 
            [f"{c.name} (ID: {c.id})" for c in manager.courses]
        )
        
        course_id = int(selected_course_name.split("ID: ")[1].split(")")[0])
        course = manager.find_course_by_id(course_id)
        
        if course:
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Add Lesson**")
                with st.form("add_lesson_form"):
                    lesson_id = st.number_input("Lesson ID", min_value=1, step=1)
                    day = st.selectbox("Day", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
                    start_time = st.time_input("Start Time")
                    room = st.text_input("Room")
                    
                    if st.form_submit_button("Add Lesson"):
                        if lesson_id and day and start_time and room:
                            lesson_data = {
                                "lesson_id": lesson_id,
                                "day": day,
                                "start_time": str(start_time),
                                "room": room
                            }
                            course.add_lesson(**lesson_data)
                            manager._save_data()
                            st.success(f"Added lesson to {course.name}")
                            st.rerun()
            
            with col2:
                st.write("**Current Lessons**")
                if course.lessons:
                    for i, lesson in enumerate(course.lessons):
                        st.write(f"**Lesson {lesson.get('lesson_id', 'N/A')}:**")
                        st.write(f"- Day: {lesson.get('day', 'N/A')}")
                        st.write(f"- Time: {lesson.get('start_time', 'N/A')}")
                        st.write(f"- Room: {lesson.get('room', 'N/A')}")
                        st.write("---")
                else:
                    st.write("No lessons scheduled")

    st.divider()

    # --- Student Management for Courses ---
    st.subheader("👥 Student Enrollment Management")
    
    if manager.courses and manager.students:
        selected_course_for_students = st.selectbox(
            "Select Course for Student Management", 
            [f"{c.name} (ID: {c.id})" for c in manager.courses],
            key="student_mgmt_course"
        )
        
        course_id = int(selected_course_for_students.split("ID: ")[1].split(")")[0])
        course = manager.find_course_by_id(course_id)
        
        if course:
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Add Students to Course**")
                available_students = [s for s in manager.students if s.id not in course.enrolled_student_ids]
                
                if available_students:
                    student_to_add = st.selectbox(
                        "Select Student to Add",
                        [f"{s.name} (ID: {s.id})" for s in available_students]
                    )
                    
                    if st.button("Add Student to Course"):
                        student_id = int(student_to_add.split("ID: ")[1].split(")")[0])
                        
                        # Check if student is already enrolled
                        if student_id in course.enrolled_student_ids:
                            st.warning("Student is already enrolled in this course")
                        else:
                            course.add_students(student_id)
                            student = manager.find_student_by_id(student_id)
                            if student:
                                student.enroll_course(course.id)
                            manager._save_data()
                            st.success("Student added to course!")
                            st.rerun()
                else:
                    st.write("All students are already enrolled or no students available")
            
            with col2:
                st.write("**Remove Students from Course**")
                if course.enrolled_student_ids:
                    enrolled_students = []
                    for student_id in course.enrolled_student_ids:
                        student = manager.find_student_by_id(student_id)
                        if student:
                            enrolled_students.append(f"{student.name} (ID: {student.id})")
                    
                    if enrolled_students:
                        student_to_remove = st.selectbox(
                            "Select Student to Remove",
                            enrolled_students
                        )
                        
                        if st.button("Remove Student from Course"):
                            student_id = int(student_to_remove.split("ID: ")[1].split(")")[0])
                            
                            # Check if student is enrolled
                            if student_id not in course.enrolled_student_ids:
                                st.warning("Student is not enrolled in this course")
                            else:
                                course.remove_students(student_id)
                                student = manager.find_student_by_id(student_id)
                                if student:
                                    student.drop_course(course.id)
                                manager._save_data()
                                st.success("Student removed from course!")
                                st.rerun()
                else:
                    st.write("No students enrolled in this course")

    st.divider()

    # --- View All Courses ---
    st.subheader("📋 All Courses")
    if st.button("Refresh Course List"):
        st.rerun()
    
    if manager.courses:
        for course in manager.courses:
            teacher = manager.find_teacher_by_id(course.teacher_id)
            teacher_name = teacher.name if teacher else "Unknown"
            
            with st.expander(f"{course.name} (ID: {course.id}) - {course.instrument}"):
                st.write(f"**Teacher:** {teacher_name} (ID: {course.teacher_id})")
                st.write(f"**Instrument:** {course.instrument}")
                st.write(f"**Enrolled Students:** {len(course.enrolled_student_ids)}")
                st.write(f"**Total Lessons:** {len(course.lessons)}")
                
                # Show enrolled students
                if course.enrolled_student_ids:
                    st.write("**Students:**")
                    for student_id in course.enrolled_student_ids:
                        student = manager.find_student_by_id(student_id)
                        if student:
                            st.write(f"- {student.name} (ID: {student.id})")
                
                # Show lessons
                if course.lessons:
                    st.write("**Lessons:**")
                    for lesson in course.lessons:
                        st.write(f"- {lesson.get('day', 'N/A')} at {lesson.get('start_time', 'N/A')} in {lesson.get('room', 'N/A')}")
                
                # Quick actions
                col1, col2 = st.columns(2)
                with col1:
                    if st.button(f"Show Student Count", key=f"count_{course.id}"):
                        count = course.student_count()
                        st.write(f"Total students: {count}")
                
                with col2:
                    if st.button(f"View Lessons", key=f"lessons_{course.id}"):
                        course.view_lessons()
                        st.write("Check console for detailed lesson view")
    else:
        st.write("No courses found")