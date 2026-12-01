import unittest

from student_management import Student, Course


class TestStudent(unittest.TestCase):

    def setUp(self):
        self.student = Student(
            "S001",
            "Mahgol",
            "mahgol@example.com",
            "Computer Engineering"
        )

        self.course = Course(
            "CS101",
            "Introduction to Programming",
            3
        )

    def test_student_enrollment(self):
        self.student.enroll(self.course)

        self.assertEqual(len(self.student.enrollments), 1)
        self.assertEqual(
            self.student.enrollments[0].course.course_code,
            "CS101"
        )

    def test_student_information(self):
        self.assertEqual(self.student.student_id, "S001")
        self.assertEqual(self.student.name, "Mahgol")
        self.assertEqual(self.student.email, "mahgol@example.com")
        self.assertEqual(
            self.student.major,
            "Computer Engineering"
        )


if __name__ == "__main__":
    unittest.main()