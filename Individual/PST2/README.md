FIT1056-Sem2-2025

My portfolio for FIT1056 in Sem 2 2025
Repository / Project Access

The full project is available on GitHub:
https://github.com/ktan0233/FIT1056-Sem2-2025

MSMS - Multi-System Management Simulation (PST2)

This project is a Python-based Multi-System Management Simulation (MSMS) developed as part of the FIT1056 - Semester 2, 2025 coursework. This is the PST2 (Persistence Upgrade) version of the project, which improves upon the original PST1 by solving the "Amnesia & Chaos" problem: all data is now saved permanently in a structured msms.json file.

The system simulates a menu-driven user interface, supporting students and teachers with full CRUD operations, attendance tracking, and secure updates.


Project Structure

FIT1056-SEM2-2025/
├── Individual/
│ └── PST2/
│ └── pst2_main.py # Main simulation script with persistence
│ └── msms.json # Automatically generated data storage file
| └── README.md # Project documentation (this file)

Project Features:
1.Menu-driven user interface with clear prompts
2.Full CRUD(create, read, upload, delete) operations for students and teachers
3.Data persistence via msms.json
4.Modular and organized code using functions
5.Attendance check-in/check-out and view attendance system for students
6.Input validation and secure password updates

What user can do?
Student:
1.Check and edit(check-in check-out) attendance(course id needed)
2.Register(for new student)
3.Edit their info, such as : instrument,password(for enrolled student)
4.Quit for school
5.Print student card

Teacher:
1..Register(for new teacher)
2.Edit their info, such as : speciality,password(for current teacher)
3.Resign


Both:
-Search engine to find people using id( both student and teacher)


Test data
-In my MSMS_PST2.py , I have added some pretest data included (msms.josn file):
{
    "students": [
        {
            "id": 1,
            "name": "Alice Tan",
            "password": "alice123",
            "instrument": [
                "Piano",
                "Violin"
            ]
        },
        {
            "id": 2,
            "name": "Bob Lee",
            "password": "bobpass",
            "instrument": [
                "Guitar"
            ]
        }
    ],
    "teachers": [
        {
            "id": 1,
            "name": "Mr John",
            "password": "john123",
            "speciality": [
                "Piano",
                "Theory"
            ]
        },
        {
            "id": 2,
            "name": "Ms Sarah",
            "password": "sarahpass",
            "speciality": [
                "Guitar",
                "Composition"
            ]
        }
    ],
    "courses": [
        {
            "id": "C001",
            "name": "Piano Level 1",
            "teacher_id": 1
        },
        {
            "id": "C002",
            "name": "Guitar Level 1",
            "teacher_id": 2
        }
    ],
    "attendance": [
        {
            "student_id": 1,
            "course_id": "C001",
            "check_in": "2025-08-14T10:00:00",
            "check_out": "2025-08-14T11:00:00"
        },
        {
            "student_id": 2,
            "course_id": "C002",
            "check_in": "2025-08-14T12:00:00",
            "check_out": null
        }
    ],
    "next_student_id": 5,
    "next_teacher_id": 3
}



Pre-setup Conditions:
-Python 3.10 or above

How to Set Up:
1. Clone the repositoy:
terminal command:
    git clone https://github.com/ktan0233/FIT1056-Sem2-2025.git
    cd FIT1056-Sem2-2025
2. Move to PST2 file:
terminal command:
    cd Individual/PST2
3. Run the program
terminal command:
    python MSMS_PST2.py
if pyhton v3:
terminal command:
    python3 MSMS_PST2.py

Tips While Running:
1.Always use numeric inputs when prompted.
2.Follow on-screen instructions to avoid invalid input errors.
3.If prompted to enter "q" to quit, input lowercase q.
4.Make sure you are inside the correct folder and running the correct script file: MSMS_PST2.py


Declaration:
I have used AI tools (e.g., GitHub Copilot) to assist with code suggestions and fixing errors. The core functionality, design, and implementation were done individually.

