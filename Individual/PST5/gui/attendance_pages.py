# gui/attendance_pages.py
import streamlit as st
import pandas as pd
from datetime import datetime

def show_attendance_page(manager):
    """Renders the attendance records and analytics page."""
    st.header("📋 Attendance Records")

    # --- Overall Attendance Statistics ---
    st.subheader("📊 Attendance Statistics")
    
    if manager.attendance_log:
        total_records = len(manager.attendance_log)
        checkins = len([r for r in manager.attendance_log if r['action'] == 'check-in'])
        checkouts = len([r for r in manager.attendance_log if r['action'] == 'check-out'])
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Records", total_records)
        with col2:
            st.metric("Total Check-ins", checkins)
        with col3:
            st.metric("Total Check-outs", checkouts)
        with col4:
            st.metric("Currently In Class", checkins - checkouts)
    else:
        st.info("No attendance records available")

    st.divider()

    # --- View All Attendance Records ---
    st.subheader("📜 All Attendance Records")
    
    if manager.attendance_log:
        # Convert to DataFrame for better display
        df_records = []
        for record in manager.attendance_log:
            df_records.append({
                'Student ID': record['student_id'],
                'Student Name': record['student_name'],
                'Course ID': record['course_id'],
                'Course Name': record['course_name'],
                'Action': record['action'],
                'Timestamp': record['timestamp']
            })
        
        df = pd.DataFrame(df_records)
        
        # Sort by timestamp (most recent first)
        df['Timestamp'] = pd.to_datetime(df['Timestamp'])
        df = df.sort_values('Timestamp', ascending=False)
        df['Timestamp'] = df['Timestamp'].dt.strftime('%Y-%m-%d %H:%M:%S')
        
        # Add filters
        col1, col2 = st.columns(2)
        
        with col1:
            action_filter = st.selectbox("Filter by Action", ["All", "check-in", "check-out"])
        
        with col2:
            if manager.students:
                student_names = ["All"] + [s.name for s in manager.students]
                student_filter = st.selectbox("Filter by Student", student_names)
            else:
                student_filter = "All"
        
        # Apply filters
        filtered_df = df.copy()
        
        if action_filter != "All":
            filtered_df = filtered_df[filtered_df['Action'] == action_filter]
        
        if student_filter != "All":
            filtered_df = filtered_df[filtered_df['Student Name'] == student_filter]
        
        # Display filtered results
        st.dataframe(filtered_df, use_container_width=True)
        
        # Download option
        csv = filtered_df.to_csv(index=False)
        st.download_button(
            label="📥 Download Attendance Records as CSV",
            data=csv,
            file_name=f"attendance_records_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime='text/csv'
        )
    else:
        st.info("No attendance records to display")

    st.divider()

    # --- Individual Student Attendance ---
    st.subheader("👤 Individual Student Attendance")
    
    if manager.students:
        student_options = {f"{s.name} (ID: {s.id})": s.id for s in manager.students}
        selected_student = st.selectbox("Select Student to View Attendance", student_options.keys())
        
        if st.button("View Student Attendance"):
            student_id = student_options[selected_student]
            student = manager.find_student_by_id(student_id)
            
            if student:
                st.write(f"**Attendance for {student.name} (ID: {student.id})**")
                
                # Filter attendance records for this student
                student_records = [r for r in manager.attendance_log if r['student_id'] == student_id]
                
                if student_records:
                    # Create DataFrame for this student
                    student_df_records = []
                    for record in student_records:
                        student_df_records.append({
                            'Course Name': record['course_name'],
                            'Action': record['action'],
                            'Timestamp': record['timestamp']
                        })
                    
                    student_df = pd.DataFrame(student_df_records)
                    student_df['Timestamp'] = pd.to_datetime(student_df['Timestamp'])
                    student_df = student_df.sort_values('Timestamp', ascending=False)
                    student_df['Timestamp'] = student_df['Timestamp'].dt.strftime('%Y-%m-%d %H:%M:%S')
                    
                    st.dataframe(student_df, use_container_width=True)
                    
                    # Student attendance statistics
                    student_checkins = len([r for r in student_records if r['action'] == 'check-in'])
                    student_checkouts = len([r for r in student_records if r['action'] == 'check-out'])
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Total Check-ins", student_checkins)
                    with col2:
                        st.metric("Total Check-outs", student_checkouts)
                    with col3:
                        st.metric("Classes Attended", student_checkins)
                    
                    # Show courses attended
                    courses_attended = list(set([r['course_name'] for r in student_records]))
                    st.write(f"**Courses Attended:** {', '.join(courses_attended)}")
                else:
                    st.info(f"No attendance records found for {student.name}")
    else:
        st.warning("No students available")

    st.divider()

    # --- Course Attendance Summary ---
    st.subheader("📚 Course Attendance Summary")
    
    if manager.courses:
        course_options = {f"{c.name} (ID: {c.id})": c.id for c in manager.courses}
        selected_course = st.selectbox("Select Course to View Attendance", course_options.keys())
        
        if st.button("View Course Attendance"):
            course_id = course_options[selected_course]
            course = manager.find_course_by_id(course_id)
            
            if course:
                st.write(f"**Attendance for {course.name} (ID: {course.id})**")
                
                # Filter attendance records for this course
                course_records = [r for r in manager.attendance_log if r['course_id'] == course_id]
                
                if course_records:
                    # Create DataFrame for this course
                    course_df_records = []
                    for record in course_records:
                        course_df_records.append({
                            'Student Name': record['student_name'],
                            'Action': record['action'],
                            'Timestamp': record['timestamp']
                        })
                    
                    course_df = pd.DataFrame(course_df_records)
                    course_df['Timestamp'] = pd.to_datetime(course_df['Timestamp'])
                    course_df = course_df.sort_values('Timestamp', ascending=False)
                    course_df['Timestamp'] = course_df['Timestamp'].dt.strftime('%Y-%m-%d %H:%M:%S')
                    
                    st.dataframe(course_df, use_container_width=True)
                    
                    # Course attendance statistics
                    course_checkins = len([r for r in course_records if r['action'] == 'check-in'])
                    course_checkouts = len([r for r in course_records if r['action'] == 'check-out'])
                    unique_students = len(set([r['student_id'] for r in course_records]))
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("Total Check-ins", course_checkins)
                    with col2:
                        st.metric("Total Check-outs", course_checkouts)
                    with col3:
                        st.metric("Unique Students", unique_students)
                    
                    # Show most active students in this course
                    student_activity = {}
                    for record in course_records:
                        student_name = record['student_name']
                        if student_name not in student_activity:
                            student_activity[student_name] = 0
                        if record['action'] == 'check-in':
                            student_activity[student_name] += 1
                    
                    if student_activity:
                        st.write("**Most Active Students:**")
                        sorted_activity = sorted(student_activity.items(), key=lambda x: x[1], reverse=True)
                        for student_name, checkins in sorted_activity[:5]:
                            st.write(f"- {student_name}: {checkins} check-ins")
                else:
                    st.info(f"No attendance records found for {course.name}")
    else:
        st.warning("No courses available")

    st.divider()

    # --- Manual Attendance Management ---
    st.subheader("✏️ Manual Attendance Entry")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Add Manual Check-in**")
        with st.form("manual_checkin"):
            if manager.students and manager.courses:
                student_list = {f"{s.name} (ID: {s.id})": s.id for s in manager.students}
                course_list = {f"{c.name} (ID: {c.id})": c.id for c in manager.courses}
                
                manual_student = st.selectbox("Select Student", student_list.keys(), key="manual_student_in")
                manual_course = st.selectbox("Select Course", course_list.keys(), key="manual_course_in")
                
                if st.form_submit_button("Manual Check-in"):
                    student_id = student_list[manual_student]
                    course_id = course_list[manual_course]
                    
                    student = manager.find_student_by_id(student_id)
                    course = manager.find_course_by_id(course_id)
                    
                    if not student or not course:
                        st.error("❌ Invalid student or course selection")
                    elif course_id not in student.enrolled_course_ids:
                        st.error(f"❌ {student.name} is not enrolled in {course.name}")
                    else:
                        success = manager.check_in(student_id, course_id)
                        if success:
                            st.success("✅ Manual check-in recorded!")
                            st.rerun()
                        else:
                            st.error("❌ Failed to record check-in")
    with col2:
        st.write("**Add Manual Check-out**")
        with st.form("manual_checkout"):
            if manager.students and manager.courses:
                manual_student_out = st.selectbox("Select Student", student_list.keys(), key="manual_student_out")
                manual_course_out = st.selectbox("Select Course", course_list.keys(), key="manual_course_out")
                
                if st.form_submit_button("Manual Check-out"):
                    student_id = student_list[manual_student_out]
                    course_id = course_list[manual_course_out]
                    
                    student = manager.find_student_by_id(student_id)
                    course = manager.find_course_by_id(course_id)
                    
                    if not student or not course:
                        st.error("❌ Invalid student or course selection")
                    elif course_id not in student.enrolled_course_ids:
                        st.error(f"❌ {student.name} is not enrolled in {course.name}")
                    else:
                        success = manager.check_out(student_id, course_id)
                        if success:
                            st.success("🚪 Manual check-out recorded!")
                            st.rerun()
                        else:
                            st.error("❌ Failed to record check-out")