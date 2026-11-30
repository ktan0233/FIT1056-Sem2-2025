# PST3 - Music School Management System (MSMS)

## 1. Introduction
This project is a Music School Management System (MSMS) implemented in Python using an object-oriented programming approach.  
The system allows managing students, teachers, and courses, while also handling enrollments and attendance.  
Data persistence is achieved using a JSON file.

---

##2. Project Structure
PST3/
├── main.py # Entry point of the program (CLI menu)
├── app/
│ ├── init.py # Marks the folder as a Python package
│ ├── user.py # Base User class
│ ├── student.py # StudentUser class (inherits from User)
│ ├── teacher.py # TeacherUser and Course classes
│ └── schedule.py # ScheduleManager class (handles business logic and data)
└── data/
└── msms.json # JSON file storing students, teachers, courses, and attendance


##3. Features
- User login system (students and teachers)
- Manage courses
  - Add / remove students, teachers, and courses
  - Enroll students into courses
  - Assign teachers to courses
  - Switch students between courses
- Attendance tracking
  - Student check-in
  - Student check-out
- Viewing options
  - View all students, teachers, and courses
  - View daily roster of lessons
  - View attendance logs


##4. How to Run
1. Clone the repository:

   git clone https://github.com/<ktan0233>/<FIT1056-Sem2-2025>.git
   cd <FIT1056-Sem2-2025>/PST3
Run the program:
        python main.py