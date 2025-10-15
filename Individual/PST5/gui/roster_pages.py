# # gui/roster_pages.py
# import streamlit as st
# import pandas as pd

# def show_roster_page(manager):
#     """Renders the daily roster and check-in functionality."""
#     st.header("Daily Roster")

#     # --- View Roster Section (remains the same) ---
#     day = st.selectbox("Select a day", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"])
#     # ... (code to display the dataframe) ...
    
#     # --- Student Check-in Section (now works correctly) ---
#     st.subheader("Student Check-in")
#     with st.form("check_in_form"):
#         # To make this user-friendly, we should populate the dropdowns dynamically.
#         # Get lists of student names and course names from the manager.
#         student_list = {s.name: s.id for s in manager.students}
#         course_list = {c.name: c.id for c in manager.courses}
        
#         selected_student_name = st.selectbox("Select Student", student_list.keys())
#         selected_course_name = st.selectbox("Select Course", course_list.keys())
        
#         submitted = st.form_submit_button("Check-in Student")

#         if submitted:
#             # Convert the selected names back to IDs
#             student_id = student_list[selected_student_name]
#             course_id = course_list[selected_course_name]

#             # This call now works because we implemented the method in PST3.
#             success = manager.check_in(student_id, course_id)

#             if success:
#                 st.success(f"Checked in {selected_student_name} for {selected_course_name}!")
#             else:
#                 # The manager's print statements will go to the console, but we can add a GUI error too.
#                 st.error("Check-in failed. See console for details. (Is the student enrolled in that course?)")

# gui/roster_pages.py
import streamlit as st
import pandas as pd

def show_roster_page(manager):
    """Renders the daily roster and check-in functionality."""
    st.header("📅 Daily Roster")

    # --- View Roster Section ---
    st.subheader("🗓️ Daily Schedule")
    
    day = st.selectbox("Select a day", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
    
    if st.button("Show Schedule"):
        # Get all lessons for the selected day
        daily_lessons = []
        
        for course in manager.courses:
            for lesson in course.lessons:
                if lesson.get('day') == day:
                    teacher = manager.find_teacher_by_id(course.teacher_id)
                    teacher_name = teacher.name if teacher else "Unknown"
                    
                    lesson_info = {
                        'Course': course.name,
                        'Instrument': course.instrument,
                        'Teacher': teacher_name,
                        'Time': lesson.get('start_time', 'N/A'),
                        'Room': lesson.get('room', 'N/A'),
                        'Students Enrolled': len(course.enrolled_student_ids),
                        'Course ID': course.id
                    }
                    daily_lessons.append(lesson_info)
        
        if daily_lessons:
            df = pd.DataFrame(daily_lessons)
            df = df.sort_values('Time')
            st.dataframe(df, use_container_width=True)
            
            # Show detailed student list for each course
            st.subheader(f"📋 Students Enrolled for {day}")
            for course in manager.courses:
                course_has_lesson = any(lesson.get('day') == day for lesson in course.lessons)
                if course_has_lesson and course.enrolled_student_ids:
                    st.write(f"**{course.name}:**")
                    for student_id in course.enrolled_student_ids:
                        student = manager.find_student_by_id(student_id)
                        if student:
                            st.write(f"  - {student.name} (ID: {student.id})")
        else:
            st.info(f"No lessons scheduled for {day}")

    st.divider()
    
    # --- Student Check-in/Check-out Section ---
    st.subheader("✅ Student Attendance")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Check-in Student**")
        with st.form("check_in_form"):
            if manager.students and manager.courses:
                student_list = {f"{s.name} (ID: {s.id})": s.id for s in manager.students}
                course_list = {f"{c.name} (ID: {c.id})": c.id for c in manager.courses}
                
                selected_student_name = st.selectbox("Select Student", student_list.keys(), key="checkin_student")
                selected_course_name = st.selectbox("Select Course", course_list.keys(), key="checkin_course")
                
                submitted = st.form_submit_button("Check-in Student")

                if submitted:
                    student_id = student_list[selected_student_name]
                    course_id = course_list[selected_course_name]
                    
                    student = manager.find_student_by_id(student_id)
                    course = manager.find_course_by_id(course_id)
                    
                    if not student or not course:
                        st.error("❌ Invalid student or course selection")
                    elif course_id not in student.enrolled_course_ids:
                        st.error(f"❌ {student.name} is not enrolled in {course.name}")
                    else:
                        success = manager.check_in(student_id, course_id)
                        if success:
                            st.success(f"✅ Checked in {student.name} for {course.name}!")
                        else:
                            st.error("❌ Check-in failed. Please try again.")
            else:
                st.warning("No students or courses available")
    
    with col2:
        st.write("**Check-out Student**")
        with st.form("check_out_form"):
            if manager.students and manager.courses:
                selected_student_name_out = st.selectbox("Select Student", student_list.keys(), key="checkout_student")
                selected_course_name_out = st.selectbox("Select Course", course_list.keys(), key="checkout_course")
                
                submitted_out = st.form_submit_button("Check-out Student")

                if submitted_out:
                    student_id = student_list[selected_student_name_out]
                    course_id = course_list[selected_course_name_out]
                    
                    student = manager.find_student_by_id(student_id)
                    course = manager.find_course_by_id(course_id)
                    
                    if not student or not course:
                        st.error("❌ Invalid student or course selection")
                    elif course_id not in student.enrolled_course_ids:
                        st.error(f"❌ {student.name} is not enrolled in {course.name}")
                    else:
                        success = manager.check_out(student_id, course_id)
                        if success:
                            st.success(f"🚪 Checked out {student.name} from {course.name}!")
                        else:
                            st.error("❌ Check-out failed. Please try again.")
            else:
                st.warning("No students or courses available")

    st.divider()

    # --- Quick Attendance Overview ---
    st.subheader("📊 Today's Attendance Summary")
    
    if manager.attendance_log:
        # Get today's records (simplified - showing recent records)
        recent_records = sorted(manager.attendance_log, key=lambda x: x['timestamp'], reverse=True)[:10]
        
        if recent_records:
            st.write("**Recent Attendance Activity:**")
            for record in recent_records:
                action_emoji = "✅" if record['action'] == 'check-in' else "🚪"
                st.write(f"{action_emoji} {record['student_name']} - {record['course_name']} - {record['action']} at {record['timestamp'][:19]}")
        
        # Show summary stats
        checkins_today = len([r for r in manager.attendance_log if r['action'] == 'check-in'])
        checkouts_today = len([r for r in manager.attendance_log if r['action'] == 'check-out'])
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Total Check-ins", checkins_today)
        with col2:
            st.metric("Total Check-outs", checkouts_today)
        with col3:
            st.metric("Currently In Class", checkins_today - checkouts_today)
    else:
        st.info("No attendance records yet")

    st.divider()

    # --- Live Course Status ---
    st.subheader("🎯 Course Status Overview")
    
    if manager.courses:
        for course in manager.courses:
            with st.expander(f"{course.name} - {course.instrument}"):
                teacher = manager.find_teacher_by_id(course.teacher_id)
                teacher_name = teacher.name if teacher else "Unknown"
                
                col1, col2 = st.columns(2)
                
                with col1:
                    st.write(f"**Teacher:** {teacher_name}")
                    st.write(f"**Enrolled Students:** {len(course.enrolled_student_ids)}")
                    st.write(f"**Scheduled Lessons:** {len(course.lessons)}")
                
                with col2:
                    # Show recent attendance for this course
                    course_attendance = [r for r in manager.attendance_log if r['course_id'] == course.id]
                    recent_course_attendance = sorted(course_attendance, key=lambda x: x['timestamp'], reverse=True)[:3]
                    
                    if recent_course_attendance:
                        st.write("**Recent Activity:**")
                        for record in recent_course_attendance:
                            action_emoji = "✅" if record['action'] == 'check-in' else "🚪"
                            st.write(f"{action_emoji} {record['student_name']} ({record['action']})")
                    else:
                        st.write("**Recent Activity:** None")
    else:
        st.info("No courses available")