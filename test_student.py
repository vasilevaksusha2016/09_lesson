import pytest
from StudentTable import StudentTable

db_connection_string = "postgresql://postgres:p2025s@localhost:5432/QA"


@pytest.fixture
def student_table():
    db = StudentTable(db_connection_string)
    yield db


def test_create_student(student_table):
    user_id = 123456789
    level = "Beginner"
    education_form = "personal"
    subject_id = 1

    student_table.create_student(user_id, level, education_form, subject_id)
    result_created = student_table.get_student(user_id)

    assert result_created["user_id"] == user_id
    assert result_created["level"] == level
    assert result_created["education_form"] == education_form
    assert result_created["subject_id"] == subject_id

    student_table.delete_student(user_id)


def test_change_student(student_table):
    user_id = 123456789
    level = "Beginner"
    education_form = "personal"
    subject_id = 1

    student_table.create_student(user_id, level, education_form, subject_id)

    new_level = "Pre-Intermediate"
    student_table.change_level(user_id, new_level)
    result_change = student_table.get_student(user_id)

    assert result_change["level"] == new_level

    student_table.delete_student(user_id)


def test_delete_student(student_table):
    user_id = 123456789
    level = "Beginner"
    education_form = "personal"
    subject_id = 1

    student_table.create_student(user_id, level, education_form, subject_id)

    deleted_student = student_table.delete_student(user_id)

    assert deleted_student is None
