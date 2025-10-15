# gui/main_dashboard.py
import streamlit as st
from app.schedule import ScheduleManager
from gui.student_pages import show_student_management_page
from gui.teacher_pages import show_teacher_management_page
from gui.course_pages import show_course_management_page
from gui.roster_pages import show_roster_page
from gui.attendance_pages import show_attendance_page
from gui.finance_pages import show_finance_page
from app.admin_utils import backup_data
def launch():
    """Sets up the main Streamlit application window and navigation."""
    st.set_page_config(layout="wide", page_title="Music School Management System")

    # Instantiate the "brain" of our app ONCE and store it in the session state.
    # This is crucial so the manager object persists as we switch pages.
    if 'manager' not in st.session_state:
        st.session_state.manager = ScheduleManager()

    st.sidebar.title("🎵 MSMS Navigation")
    # Create a radio button menu in the sidebar for page navigation.
    page = st.sidebar.radio("Go to", [
        "Student Management", 
        "Teacher Management", 
        "Course Management",
        "Daily Roster", 
        "Attendance Records",
        "Finance & Payments",
        "System Overview"
    ])

    # Use an if/elif block to call the correct function to render the selected page.
    if page == "Student Management":
        show_student_management_page(st.session_state.manager)
    elif page == "Teacher Management":
        show_teacher_management_page(st.session_state.manager)
    elif page == "Course Management":
        show_course_management_page(st.session_state.manager)
    elif page == "Daily Roster":
        show_roster_page(st.session_state.manager)
    elif page == "Attendance Records":
        show_attendance_page(st.session_state.manager)
    elif page == "Finance & Payments":
        show_finance_page(st.session_state.manager)
    elif page == "System Overview":
        show_system_overview(st.session_state.manager)

def show_system_overview(manager):
    """Display system overview with all data"""
    st.header("🎓 Music School Management System Overview")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Students", len(manager.students))
    with col2:
        st.metric("Total Teachers", len(manager.teachers))
    with col3:
        st.metric("Total Courses", len(manager.courses))
    
    st.subheader("📊 Quick Stats")
    if manager.attendance_log:
        st.metric("Total Attendance Records", len(manager.attendance_log))
    else:
        st.metric("Total Attendance Records", 0)
    
    # Show recent activity
    st.subheader("📈 Recent Activity")
    if manager.attendance_log:
        recent_records = sorted(manager.attendance_log, key=lambda x: x['timestamp'], reverse=True)[:5]
        for record in recent_records:
            st.write(f"🔸 {record['student_name']} {record['action']} for {record['course_name']} at {record['timestamp'][:19]}")
    else:
        st.write("No recent activity")


def show_system_overview(manager):
    """Display system overview with all data"""
    st.header("🎓 Music School Management System Overview")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Students", len(manager.students))
    with col2:
        st.metric("Total Teachers", len(manager.teachers))
    with col3:
        st.metric("Total Courses", len(manager.courses))
    
    st.subheader("📊 Quick Stats")
    if manager.attendance_log:
        st.metric("Total Attendance Records", len(manager.attendance_log))
    else:
        st.metric("Total Attendance Records", 0)
    
    # Show recent activity
    st.subheader("📈 Recent Activity")
    if manager.attendance_log:
        recent_records = sorted(manager.attendance_log, key=lambda x: x['timestamp'], reverse=True)[:5]
        for record in recent_records:
            st.write(f"🔸 {record['student_name']} {record['action']} for {record['course_name']} at {record['timestamp'][:19]}")
    else:
        st.write("No recent activity")
    
    st.divider()
    
    # Admin Tools Section
    st.subheader("🔧 Admin Tools")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**Data Backup**")
        st.write("Create a backup of the current system data")
        if st.button("💾 Backup Now", type="primary"):
            success = backup_data()
            if success:
                st.success("✅ Data backup created successfully!")
                st.balloons()
            else:
                st.error("❌ Failed to create backup. Check console for details.")
    
    with col2:
        st.write("**System Information**")
        st.write(f"📁 Data file: data/msms.json")
        st.write(f"📝 Log file: msms.log")
        st.write(f"💾 Backups: data/backups/")
        
        # Show backup status
        import os
        if os.path.exists("data/backups"):
            backup_files = [f for f in os.listdir("data/backups") if f.endswith(".json")]
            st.write(f"🗂️ Backup files: {len(backup_files)}")
        else:
            st.write("🗂️ Backup files: 0")