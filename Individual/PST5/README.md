# 🎵 Music School Management System (MSMS)

A comprehensive music school management system built with Python and Streamlit. Features complete student/teacher/course management, attendance tracking, financial operations, automated testing, and professional admin utilities.

---

## 📁 File Structure

```
PST5/                                  # Root directory
├── app/                               # Backend logic
│   ├── user.py                        # Base User class
│   ├── student.py                     # StudentUser class
│   ├── teacher.py                     # TeacherUser & Course classes
│   ├── scheduled.py                   # ScheduleManager (main controller)
│   └── admin_utils.py                 # Logging & backup utilities
│
├── data/                              # Data storage
│   ├── msms.json                      # Main data file
│   └── backups/                       # Automatic backups
│
├── gui/                               # User interface
│   ├── main_dashboard.py              # Main navigation & system overview
│   ├── student_pages.py               # Student management UI
│   ├── teacher_pages.py               # Teacher management UI
│   ├── course_pages.py                # Course management UI
│   ├── roster_pages.py                # Daily roster & check-in/out
│   ├── attendance_pages.py            # Attendance records & analytics
│   └── finance_pages.py               # Payment recording & reports
│
├── tests/                             # Automated test suite
│   └── test_schedule_manager.py       # 22 comprehensive unit tests
│
├── main.py                            # Application entry point
└── msms.log                           # Application log file
```

---

## 🔧 Prerequisites

**Required:**
- Python 3.7+
- pip (Python package installer)

**Python Packages:**
```bash
pip install streamlit pandas pytest
```

---

## 🚀 Setup Instructions

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/music-school-management-system.git
cd music-school-management-system

# 2. Install dependencies
pip install streamlit pandas pytest

# 3. Run the application
streamlit run main.py

# 4. Access in browser
# Open: http://localhost:8501
```

---

## 🎯 System Functions

### **User Management**
- Initialize users with ID, name, and password
- Set and edit passwords
- Password verification
- Display user information

### **Student Operations**
- Enroll in courses
- Drop from courses
- View enrolled courses
- Display student details

### **Teacher Operations**
- Assign to courses
- Remove from courses
- Track teaching specialties
- View teaching assignments

### **Course Management**
- Create courses with instruments and teachers
- Add/remove students from courses
- Schedule lessons (day, time, room)
- View enrolled students
- View scheduled lessons
- Track student count

### **Schedule Management**
- Load and save data from JSON
- Find students, teachers, and courses by ID
- Add new students, teachers, and courses
- Update ID counters automatically

### **Attendance System**
- Student check-in recording
- Student check-out recording
- View attendance logs
- Filter attendance by student
- Track currently attending students

### **Finance Operations**
- Record payments (amount, method)
- Retrieve payment history by student
- Export finance reports to CSV
- Track payment methods
- Calculate total revenue

### **Lesson Management**
- Cancel scheduled lessons with reason
- Update course schedules
- Track lesson modifications

### **Reporting**
- Export attendance reports to CSV
- Export finance reports to CSV
- Generate timestamped reports

### **Admin Utilities**
- Application logging system
- Automatic data backups on startup
- Manual backup creation
- Timestamped backup files
- Log all important operations

---

## 🖥️ GUI Features

### **Student Management**
- Search students by ID
- Register new students
- Enroll/drop students from courses
- View complete student database
- Update student passwords
- Prevent duplicate enrollments

### **Teacher Management**
- Search teachers by ID
- Register new teachers with specialties
- Assign/remove teachers from courses
- View complete teacher database
- Update teacher passwords
- Track multiple specializations

### **Course Management**
- Search courses by ID
- Create new courses
- Schedule weekly lessons
- Manage student enrollment
- View course statistics
- Track course capacity

### **Daily Roster**
- View schedules by weekday
- Check-in students to classes
- Check-out students from classes
- View live attendance status
- Display enrolled student lists
- Show activity summaries

### **Attendance Records**
- Statistics dashboard
- Complete attendance log with filtering
- Individual student attendance history
- Course-specific attendance analytics
- Manual attendance entry
- CSV export functionality
- Filter by action type or student

### **Finance & Payments**
- Record student payments
- View payment history per student
- Revenue dashboard
- Transaction statistics
- Payment method tracking
- Export financial reports
- Support multiple payment methods

### **System Overview**
- Display key metrics (students, teachers, courses)
- Show recent activity feed
- Manual backup button
- System information display
- Backup file count

---

## 🧪 Testing

### **Run Tests**

```bash
# Install pytest
pip install pytest

# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test
pytest tests/test_schedule_manager.py::test_add_student

# Generate coverage report
pip install pytest-cov
pytest --cov=app
```

### **Test Coverage (22 Tests)**

**Student Management:** Add student, find by ID, not found  
**Teacher Management:** Add teacher  
**Course Management:** Add course, invalid teacher, enrollment  
**Finance System:** Record payment, invalid student, payment history, empty history, multiple payments  
**Attendance System:** Check-in success, check-in not enrolled, check-out success  
**Lesson Management:** Cancel lesson, cancel non-existent  
**Reporting:** Export finance, export attendance, invalid type  
**Data Persistence:** Save and load data  

**Expected Output:**
```
======================== 22 passed in 2.34s ==========================
```

---

## 📝 Application Logs

**Log File:** `msms.log` (auto-generated)

**Tracks:**
- Application lifecycle
- User operations (add, update, delete)
- Payment recordings
- Attendance events
- Report exports
- Data backups
- Errors and warnings

**Example:**
```
2025-01-15 10:00:00 - INFO - MSMS Application Started
2025-01-15 10:01:23 - INFO - Student 'Alice Johnson' added with ID 6
2025-01-15 10:02:45 - INFO - Payment of $150.0 recorded
2025-01-15 10:03:12 - INFO - Check-in: Student Bob checked into Guitar
```

---

## 💾 Backup System

**Automatic Backups:**
- Created on application startup
- Saved to `data/backups/` folder
- Timestamped: `msms_backup_YYYY-MM-DD_HH-MM-SS.json`

**Manual Backups:**
- Click "Backup Now" in System Overview
- Same format and location

---

## 🐛 Troubleshooting

**Port already in use:**
```bash
streamlit run main.py --server.port 8502
```

**Import errors:**
```bash
# Ensure you're in PST5 root directory
cd PST5
streamlit run main.py
```

**Missing data file:**
- System creates new `msms.json` automatically
- Restore from `data/backups/` if needed

**Streamlit email prompt:**
- Press Enter to skip

---

## 📚 Daily Workflow Example

**Morning:**
1. Start application: `streamlit run main.py`
2. Check System Overview
3. Review Daily Roster

**During Classes:**
1. Check-in students via Daily Roster
2. Check-out students after class
3. Record payments via Finance page

**Administrative:**
1. Register new students/teachers
2. Create courses and schedule lessons
3. Generate reports
4. Manual backup before major changes

---

## 🎓 For Developers

**Extending:**
- Add methods in `app/scheduled.py`
- Create GUI pages in `gui/`
- Update navigation in `main_dashboard.py`
- Write tests in `tests/`

**Database Migration:**
- Replace JSON with SQL database
- Update `_load_data()` and `_save_data()`
- Keep method interfaces unchanged

---

**MSMS - Professional Music School Management Made Simple** 🎵