
import unittest
from student_manager import StudentManager


class TestStudentIntegration(unittest.TestCase):

    # Test 1: Complete student management workflow
    def test_complete_student_workflow(self):

        manager = StudentManager()

        # Step 1: Add students
        manager.add_student("Rahul", 85)
        manager.add_student("Priya", 90)

        # Step 2: Search for Rahul
        student = manager.get_student("Rahul")
        self.assertEqual(student["marks"], 85)

        # Step 3: Update Rahul's marks
        manager.update_marks("Rahul", 95)
        updated_student = manager.get_student("Rahul")
        self.assertEqual(updated_student["marks"], 95)

        # Step 4: Calculate average marks
        average = manager.calculate_average()
        self.assertEqual(average, 92.5)

        # Step 5: Delete Rahul
        result = manager.delete_student("Rahul")
        self.assertTrue(result)

        # Step 6: Verify Rahul is deleted
        self.assertIsNone(manager.get_student("Rahul"))

    # Test 2: Verify student records after deletion
    def test_delete_and_view_students(self):

        manager = StudentManager()

        manager.add_student("Amit", 80)
        manager.add_student("Neha", 90)

        manager.delete_student("Amit")

        students = manager.get_all_students()

        expected = [
            {"name": "Neha", "marks": 90}
        ]

        self.assertEqual(students, expected)


if __name__ == "__main__":
    unittest.main()
