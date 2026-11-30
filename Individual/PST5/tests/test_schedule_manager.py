# tests/test_schedule_manager.py
import pytest
import os
from app.schedule import ScheduleManager

# A pytest fixture creates a clean environment for each test function.
@pytest.fixture
def fresh_manager():
    """Creates a fresh ScheduleManager instance using a temporary test data file."""
    test_file = "test_data.json"
    # ARRANGE: Ensure no old test file exists.
    if os.path.exists(test_file):
        os.remove(test_file)
    manager = ScheduleManager(data_path=test_file)
    yield manager
    # Cleanup after test
    if os.path.exists(test_file):
        os.remove(test_file)

def test_add_student(fresh_manager):
    """Test adding a student to the system."""
    # ARRANGE: Fresh manager from fixture
    
    # ACT: Add a student
    student = fresh_manager.add_student("Test Student", "password123")
    
    # ASSERT: Check if student was added correctly
    assert len(fresh_manager.students) == 1
    assert fresh_manager.students[0].name == "Test Student"
    assert fresh_manager.students[0].password == "password123"
    assert student.id == fresh_manager.next_student_id - 1

def test_add_teacher(fresh_manager):
    """Test adding a teacher to the system."""
    # ARRANGE: Fresh manager from fixture
    
    # ACT: Add a teacher
    teacher = fresh_manager.add_teacher("Test Teacher", "teachpass", "Piano")
    
    # ASSERT: Check if teacher was added correctly
    assert len(fresh_manager.teachers) == 1
    assert fresh_manager.teachers[0].name == "Test Teacher"
    assert fresh_manager.teachers[0].speciality == "Piano"
    assert teacher.id == fresh_manager.next_teacher_id - 1

def test_add_course(fresh_manager):
    """Test adding a course to the system."""
    # ARRANGE: Add a teacher first (needed for course creation)
    teacher = fresh_manager.add_teacher("Piano Teacher", "pass123", "Piano")
    
    # ACT: Add a course
    course = fresh_manager.add_course("Beginner Piano", "Piano", teacher.id)
    
    # ASSERT: Check if course was added correctly
    assert len(fresh_manager.courses) == 1
    assert fresh_manager.courses[0].name == "Beginner Piano"
    assert fresh_manager.courses[0].instrument == "Piano"
    assert fresh_manager.courses[0].teacher_id == teacher.id

def test_add_course_invalid_teacher(fresh_manager):
    """Test adding a course with invalid teacher ID."""
    # ARRANGE: Fresh manager with no teachers
    
    # ACT: Try to add a course with invalid teacher ID
    course = fresh_manager.add_course("Test Course", "Piano", 999)
    
    # ASSERT: Course should not be created
    assert course is None
    assert len(fresh_manager.courses) == 0

def test_find_student_by_id(fresh_manager):
    """Test finding a student by ID."""
    # ARRANGE: Add a student
    student = fresh_manager.add_student("Alice", "pass123")
    
    # ACT: Find the student
    found_student = fresh_manager.find_student_by_id(student.id)
    
    # ASSERT: Student should be found
    assert found_student is not None
    assert found_student.name == "Alice"
    assert found_student.id == student.id

def test_find_student_by_id_not_found(fresh_manager):
    """Test finding a non-existent student."""
    # ARRANGE: Fresh manager with no students
    
    # ACT: Try to find non-existent student
    found_student = fresh_manager.find_student_by_id(999)
    
    # ASSERT: Should return None
    assert found_student is None

def test_record_payment_and_history(fresh_manager):
    """Test recording payment and retrieving payment history."""
    # ARRANGE: Add a student
    student = fresh_manager.add_student("Test Student", "pass123")
    student_id_to_test = student.id

    # ACT: Record a payment for that student
    success = fresh_manager.record_payment(student_id_to_test, 100.00, "Credit Card")
    
    # ACT 2: Get the payment history
    history = fresh_manager.get_payment_history(student_id_to_test)

    # ASSERT: Check the results
    assert success is True
    assert len(history) == 1
    assert history[0]['amount'] == 100.00
    assert history[0]['method'] == "Credit Card"
    assert history[0]['student_id'] == student_id_to_test
    assert history[0]['student_name'] == "Test Student"

def test_record_payment_invalid_student(fresh_manager):
    """Test recording payment for non-existent student."""
    # ARRANGE: Fresh manager with no students
    
    # ACT: Try to record payment for invalid student
    success = fresh_manager.record_payment(999, 50.00, "Cash")
    
    # ASSERT: Should fail
    assert success is False
    assert len(fresh_manager.finance_log) == 0

def test_get_payment_history_no_results(fresh_manager):
    """Test getting payment history for student with no payments."""
    # ARRANGE: Add a student but don't record any payments
    student = fresh_manager.add_student("Test Student", "pass123")
    
    # ACT: Get payment history
    history = fresh_manager.get_payment_history(student.id)
    
    # ASSERT: Should return empty list
    assert len(history) == 0
    assert history == []

def test_check_in_success(fresh_manager):
    """Test successful check-in."""
    # ARRANGE: Create student, teacher, course and enroll student
    student = fresh_manager.add_student("Test Student", "pass123")
    teacher = fresh_manager.add_teacher("Test Teacher", "tpass", "Piano")
    course = fresh_manager.add_course("Test Course", "Piano", teacher.id)
    
    # Enroll student in course
    student.enroll_course(course.id)
    course.add_students(student.id)
    
    # ACT: Check in the student
    success = fresh_manager.check_in(student.id, course.id)
    
    # ASSERT: Check-in should succeed
    assert success is True
    assert len(fresh_manager.attendance_log) == 1
    assert fresh_manager.attendance_log[0]['action'] == 'check-in'
    assert fresh_manager.attendance_log[0]['student_id'] == student.id

def test_check_in_not_enrolled(fresh_manager):
    """Test check-in fails when student not enrolled."""
    # ARRANGE: Create student and course but don't enroll
    student = fresh_manager.add_student("Test Student", "pass123")
    teacher = fresh_manager.add_teacher("Test Teacher", "tpass", "Piano")
    course = fresh_manager.add_course("Test Course", "Piano", teacher.id)
    
    # ACT: Try to check in without enrollment
    success = fresh_manager.check_in(student.id, course.id)
    
    # ASSERT: Check-in should fail
    assert success is False
    assert len(fresh_manager.attendance_log) == 0

def test_check_out_success(fresh_manager):
    """Test successful check-out."""
    # ARRANGE: Create and enroll student
    student = fresh_manager.add_student("Test Student", "pass123")
    teacher = fresh_manager.add_teacher("Test Teacher", "tpass", "Piano")
    course = fresh_manager.add_course("Test Course", "Piano", teacher.id)
    
    # Enroll student in course
    student.enroll_course(course.id)
    course.add_students(student.id)
    
    # ACT: Check out the student
    success = fresh_manager.check_out(student.id, course.id)
    
    # ASSERT: Check-out should succeed
    assert success is True
    assert len(fresh_manager.attendance_log) == 1
    assert fresh_manager.attendance_log[0]['action'] == 'check-out'
    assert fresh_manager.attendance_log[0]['student_id'] == student.id

def test_cancel_lesson(fresh_manager):
    """Test cancelling a lesson from a course."""
    # ARRANGE: Create course with a lesson
    teacher = fresh_manager.add_teacher("Test Teacher", "tpass", "Piano")
    course = fresh_manager.add_course("Test Course", "Piano", teacher.id)
    
    # Add a lesson
    lesson_data = {
        "lesson_id": 1,
        "day": "Monday",
        "start_time": "14:00",
        "room": "Room A"
    }
    course.add_lesson(**lesson_data)
    
    # ACT: Cancel the lesson
    success = fresh_manager.cancel_lesson(1, course.id, "Teacher unavailable")
    
    # ASSERT: Lesson should be cancelled
    assert success is True
    assert len(course.lessons) == 0

def test_cancel_lesson_not_found(fresh_manager):
    """Test cancelling a non-existent lesson."""
    # ARRANGE: Create course without lessons
    teacher = fresh_manager.add_teacher("Test Teacher", "tpass", "Piano")
    course = fresh_manager.add_course("Test Course", "Piano", teacher.id)
    
    # ACT: Try to cancel non-existent lesson
    success = fresh_manager.cancel_lesson(999, course.id, "Test reason")
    
    # ASSERT: Should fail
    assert success is False
    assert len(course.lessons) == 0

def test_export_finance_report(fresh_manager):
    """Test exporting finance report to CSV."""
    # ARRANGE: Add student and record payment
    student = fresh_manager.add_student("Test Student", "pass123")
    fresh_manager.record_payment(student.id, 150.00, "Cash")
    
    test_report_path = "test_finance_report.csv"
    
    # ACT: Export finance report
    success = fresh_manager.export_report("finance", test_report_path)
    
    # ASSERT: File should be created
    assert success is True
    assert os.path.exists(test_report_path)
    
    # Cleanup
    if os.path.exists(test_report_path):
        os.remove(test_report_path)

def test_export_attendance_report(fresh_manager):
    """Test exporting attendance report to CSV."""
    # ARRANGE: Create student, course, enroll, and check-in
    student = fresh_manager.add_student("Test Student", "pass123")
    teacher = fresh_manager.add_teacher("Test Teacher", "tpass", "Piano")
    course = fresh_manager.add_course("Test Course", "Piano", teacher.id)
    student.enroll_course(course.id)
    course.add_students(student.id)
    fresh_manager.check_in(student.id, course.id)
    
    test_report_path = "test_attendance_report.csv"
    
    # ACT: Export attendance report
    success = fresh_manager.export_report("attendance", test_report_path)
    
    # ASSERT: File should be created
    assert success is True
    assert os.path.exists(test_report_path)
    
    # Cleanup
    if os.path.exists(test_report_path):
        os.remove(test_report_path)

def test_export_report_invalid_type(fresh_manager):
    """Test exporting report with invalid type."""
    # ARRANGE: Fresh manager
    test_report_path = "test_invalid_report.csv"
    
    # ACT: Try to export invalid report type
    success = fresh_manager.export_report("invalid_type", test_report_path)
    
    # ASSERT: Should fail
    assert success is False
    assert not os.path.exists(test_report_path)

def test_multiple_payments_history(fresh_manager):
    """Test recording multiple payments and retrieving history."""
    # ARRANGE: Add student
    student = fresh_manager.add_student("Test Student", "pass123")
    
    # ACT: Record multiple payments
    fresh_manager.record_payment(student.id, 100.00, "Credit Card")
    fresh_manager.record_payment(student.id, 50.00, "Cash")
    fresh_manager.record_payment(student.id, 75.00, "Bank Transfer")
    
    history = fresh_manager.get_payment_history(student.id)
    
    # ASSERT: All payments should be recorded
    assert len(history) == 3
    assert history[0]['amount'] == 100.00
    assert history[1]['amount'] == 50.00
    assert history[2]['amount'] == 75.00

def test_student_enrollment(fresh_manager):
    """Test student enrollment in a course."""
    # ARRANGE: Create student and course
    student = fresh_manager.add_student("Test Student", "pass123")
    teacher = fresh_manager.add_teacher("Test Teacher", "tpass", "Piano")
    course = fresh_manager.add_course("Test Course", "Piano", teacher.id)
    
    # ACT: Enroll student
    student.enroll_course(course.id)
    course.add_students(student.id)
    
    # ASSERT: Student should be enrolled
    assert course.id in student.enrolled_course_ids
    assert student.id in course.enrolled_student_ids

def test_data_persistence(fresh_manager):
    """Test that data is saved and loaded correctly."""
    # ARRANGE: Add data to manager
    student = fresh_manager.add_student("Test Student", "pass123")
    teacher = fresh_manager.add_teacher("Test Teacher", "tpass", "Piano")
    
    # ACT: Create new manager with same data file
    new_manager = ScheduleManager(data_path=fresh_manager.data_path)
    
    # ASSERT: Data should be loaded
    assert len(new_manager.students) == 1
    assert len(new_manager.teachers) == 1
    assert new_manager.students[0].name == "Test Student"
    assert new_manager.teachers[0].name == "Test Teacher"