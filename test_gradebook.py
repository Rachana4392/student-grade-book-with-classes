"""test_gradebook.py: unit tests for gradebook.py, with Python's own unittest module.

    python -m unittest -v

Two tests are written for you as examples. TODO 6: write at least five more, one idea per test. Good tests
check the edges (exactly 90, a mark of 101), the errors (assertRaises) and saving then loading.
"""
import tempfile
import unittest
from pathlib import Path

from gradebook import Course, GradeBook, Student, grade_for


class GradeTests(unittest.TestCase):

    def test_90_is_a_plus(self):
        self.assertEqual(grade_for(90), 'A+')

    def test_average_of_three(self):
        student = Student('R01', 'Test Student')
        for code, mark in [('DS', 80), ('DB', 90), ('OS', 85)]:
            student.add_mark(code, mark)
        self.assertEqual(student.average(), 85.0)

    def test_mark_out_of_range_is_rejected(self):
        student = Student('R02', 'Test')
        with self.assertRaises(ValueError):
            student.add_mark('DS', 101)

    def test_student_without_marks_has_no_average(self):
        student = Student('R03', 'Test')
        self.assertIsNone(student.average())
        self.assertIsNone(student.grade())

    def test_mark_can_be_replaced(self):
        student = Student('R04', 'Test')
        student.add_mark('DS', 60)
        student.add_mark('DS', 90)
        self.assertEqual(student.marks['DS'], 90)

    def test_course_average_ignores_missing_marks(self):
        course = Course('DB', 'Databases')
        first = Student('R05', 'First')
        second = Student('R06', 'Second')
        course.enrol(first)
        course.enrol(second)
        course.add_mark('R05', 70)
        self.assertEqual(course.average(), 70.0)

    def test_gradebook_save_and_load(self):
        book = GradeBook('Test book')
        student = book.add_student(Student('R07', 'Saved Student'))
        student.add_mark('DS', 88)
        course = book.add_course(Course('DS', 'Data Structures'))
        course.enrol(student)
        with tempfile.TemporaryDirectory() as folder:
            file_path = Path(folder) / 'book.json'
            book.save(file_path)
            loaded = GradeBook.load(file_path)
            self.assertEqual(loaded.to_dict(), book.to_dict())


if __name__ == '__main__':
    unittest.main()
