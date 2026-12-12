
import unittest
from student_manager import StudentManager


class TestStudentManager(unittest.TestCase):

    # Test 1: Add a student
    def test_add_student(self):
        manager = StudentManager()
        result = manager.add_student("Rahul", 85)
        self.assertEqual(result, {"name": "Rahul", "marks": 85})

    # Test 2: Reject empty name
    def test_empty_student_name(self):
        manager = StudentManager()
        with self.assertRaises(ValueError):
            manager.add_student("", 85)

    # Test 3: Reject marks above 100
    def test_marks_greater_than_100(self):
        manager = StudentManager()
        with self.assertRaises(ValueError):
            manager.add_student("Priya", 120)

    # Test 4: Reject negative marks
    def test_negative_marks(self):
        manager = StudentManager()
        with self.assertRaises(ValueError):
            manager.add_student("Amit", -10)

    # Test 5: Reject text as marks
    def test_invalid_marks_type(self):
        manager = StudentManager()
        with self.assertRaises(ValueError):
            manager.add_student("Neha", "eighty")

    # Test 6: Search existing student
    def test_search_student(self):
        manager = StudentManager()
        manager.add_student("Rahul", 85)
        result = manager.get_student("Rahul")
        self.assertEqual(result, {"name": "Rahul", "marks": 85})

    # Test 7: Search nonexistent student
    def test_search_nonexistent_student(self):
        manager = StudentManager()
        result = manager.get_student("Amit")
        self.assertIsNone(result)

    # Test 8: Update marks
    def test_update_marks(self):
        manager = StudentManager()
        manager.add_student("Rahul", 85)
        result = manager.update_marks("Rahul", 95)
        self.assertEqual(result, {"name": "Rahul", "marks": 95})

    # Test 9: Update nonexistent student
    def test_update_nonexistent_student(self):
        manager = StudentManager()
        with self.assertRaises(KeyError):
            manager.update_marks("Amit", 90)

    # Test 10: Delete existing student
    def test_delete_student(self):
        manager = StudentManager()
        manager.add_student("Rahul", 85)
        result = manager.delete_student("Rahul")
        self.assertTrue(result)
        self.assertIsNone(manager.get_student("Rahul"))

    # Test 11: Delete nonexistent student
    def test_delete_nonexistent_student(self):
        manager = StudentManager()
        result = manager.delete_student("Amit")
        self.assertFalse(result)

    # Test 12: View all students
    def test_get_all_students(self):
        manager = StudentManager()
        manager.add_student("Rahul", 85)
        manager.add_student("Priya", 92)

        expected = [
            {"name": "Rahul", "marks": 85},
            {"name": "Priya", "marks": 92}
        ]

        self.assertEqual(manager.get_all_students(), expected)

    # Test 13: View empty student list
    def test_get_all_students_empty(self):
        manager = StudentManager()
        self.assertEqual(manager.get_all_students(), [])

    # Test 14: Calculate average marks
    def test_calculate_average(self):
        manager = StudentManager()
        manager.add_student("Rahul", 80)
        manager.add_student("Priya", 90)
        manager.add_student("Amit", 70)

        result = manager.calculate_average()
        self.assertEqual(result, 80.0)

    # Test 15: Calculate average with no students
    def test_calculate_average_empty(self):
        manager = StudentManager()
        result = manager.calculate_average()
        self.assertEqual(result, 0.0)

    # Test 16: Prevent duplicate student names
    def test_duplicate_student_name(self):
        manager = StudentManager()
        manager.add_student("Rahul", 85)

        with self.assertRaises(ValueError):
            manager.add_student("Rahul", 90)

    # Test 17: Reject names containing only spaces
    def test_student_name_with_only_spaces(self):
        manager = StudentManager()

        with self.assertRaises(ValueError):
            manager.add_student("   ", 85)

    # Test 18: Reject Boolean values as marks
    def test_boolean_marks(self):
        manager = StudentManager()

        with self.assertRaises(ValueError):
            manager.add_student("Rahul", True)

        with self.assertRaises(ValueError):
            manager.add_student("Priya", False)

    # Test 19: Search student without case sensitivity
    def test_case_insensitive_search(self):
        manager = StudentManager()
        manager.add_student("Rahul", 85)

        self.assertEqual(
            manager.get_student("rahul"),
            {"name": "Rahul", "marks": 85}
        )

        self.assertEqual(
            manager.get_student("RAHUL"),
            {"name": "Rahul", "marks": 85}
        )

    # Test 20: Reject invalid marks when updating student
    def test_invalid_marks_when_updating(self):
        manager = StudentManager()
        manager.add_student("Rahul", 85)

        with self.assertRaises(ValueError):
            manager.update_marks("Rahul", 120)

        self.assertEqual(manager.get_student("Rahul")["marks"], 85)

    # Test 21: Reject Boolean values when updating marks
    def test_boolean_marks_when_updating(self):
        manager = StudentManager()
        manager.add_student("Rahul", 85)

        with self.assertRaises(ValueError):
            manager.update_marks("Rahul", True)

        self.assertEqual(manager.get_student("Rahul")["marks"], 85)

    # Test 22: Prevent duplicate names with different letter cases
    def test_duplicate_name_case_insensitive(self):
        manager = StudentManager()
        manager.add_student("Rahul", 85)

        with self.assertRaises(ValueError):
            manager.add_student("rahul", 90)

    # Test 23: Accept boundary marks (0 and 100)
    def test_boundary_marks(self):
        manager = StudentManager()

        manager.add_student("Amit", 0)
        manager.add_student("Priya", 100)

        self.assertEqual(manager.get_student("Amit")["marks"], 0)
        self.assertEqual(manager.get_student("Priya")["marks"], 100)


if __name__ == "__main__":
    unittest.main()
