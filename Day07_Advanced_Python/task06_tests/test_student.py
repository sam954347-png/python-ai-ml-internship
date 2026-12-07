import pytest
from student import Student


def test_student_creation():
    student = Student("Arun", 85)
    assert student.name == "Arun"
    assert student.marks == 85


def test_student_passes():
    assert Student("Priya", 40).has_passed() is True


def test_student_fails():
    assert Student("Kumar", 25).has_passed() is False


def test_grade_a():
    assert Student("Meena", 95).grade() == "A"


def test_grade_f():
    assert Student("Ravi", 30).grade() == "F"


def test_invalid_marks():
    with pytest.raises(ValueError):
        Student("Arun", 120)


def test_empty_name():
    with pytest.raises(ValueError):
        Student("   ", 80)
