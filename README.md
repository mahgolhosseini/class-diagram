# Student Class Design

## Description

This project demonstrates how a student class design can be implemented using Python object-oriented programming.

The project includes three main classes:

- **Student** – stores student information and manages course enrollments.
- **Course** – stores course information.
- **Enrollment** – connects students with courses and stores grades.

## Project Structure

```text
class-diagram/
├── student_management.py
├── test_student_management.py
└── README.md
```

## Classes

### Student

The `Student` class stores:

- Student ID
- Name
- Email
- Major
- Course enrollments

It also provides methods to:

- Enroll in a course
- Display student information
- Display enrolled courses

### Course

The `Course` class stores:

- Course code
- Course name
- Credits

### Enrollment

The `Enrollment` class connects a student with a course and stores the student's grade.

## Testing

The project includes automated tests using Python's built-in `unittest` framework.

The test file is:

```text
test_student_management.py
```

Two test cases are included:

| Test Case | Description | Expected Result |
|---|---|---|
| TC01 | Test student enrollment | Student is successfully enrolled in the course |
| TC02 | Test student information | Student information is stored correctly |

Both test cases were executed successfully.

```text
Ran 2 tests
OK
```

## Technologies

- Python 3
- Object-Oriented Programming
- Python `unittest`

## How to Run

### Run the Student Program

```bash
python student_management.py
```

### Run the Tests

```bash
python -m unittest test_student_management.py
```

The tests should finish with:

```text
Ran 2 tests
OK
```
