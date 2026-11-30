# 🎵 Music School Management System (MSMS)

A beginner-friendly music school management system built with Python and Streamlit for managing students, teachers, courses, and attendance.

## 📖 Description

MSMS provides a web-based interface for music school administration with JSON-based data storage. Features clean code architecture and intuitive GUI designed for beginners.

## ✨ Features

**GUI Interface:**
- Web-based Streamlit interface with sidebar navigation
- Real-time data updates and CSV export functionality

**Management Capabilities:**
- **Students**: Add, search, enroll/drop courses, password management
- **Teachers**: Add, assign to courses, specialty tracking, password management  
- **Courses**: Create courses, lesson scheduling, student enrollment management
- **Attendance**: Check-in/out, attendance history, analytics, manual entry
- **Scheduling**: Daily roster view, lesson timetables, course status

## 🚀 Installation

**Prerequisites:** Python 3.7+, pip

```bash
# Clone repository
git clone "https://github.com/ktan0233/FIT1056-Sem2-2025/tree/individual/Individual/PST4"

# Navigate to directory
cd music-school-management-system

# Install dependencies
pip install streamlit pandas

# Run application
streamlit run main.py

# Access at http://localhost:8501
```

## ⚠️ Important Notes

**Security:**
- Passwords stored in plain text - implement hashing for production use
- Regularly backup `data/msms.json` file

**System Requirements:**
- Modern browser required
- Designed for single-user access
- Desktop optimization (minimum 1024x768)

**File Structure:**
```
├── app/ (backend logic)
├── data/msms.json (data storage)  
├── gui/ (interface files)
└── main.py (entry point)
```