

class StudentManager:

    def __init__(self):
        # Store student records using a dictionary
        self.students = {}

    # Validate student name
    def validate_name(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Student name cannot be empty")

        return name.strip()

    # Validate student marks
    def validate_marks(self, marks):
        if not isinstance(marks, int) or isinstance(marks, bool):
            raise ValueError("Marks must be an integer")

        if marks < 0 or marks > 100:
            raise ValueError("Marks must be between 0 and 100")

    # Add a student
    def add_student(self, name, marks):
        name = self.validate_name(name)
        self.validate_marks(marks)

        key = name.lower()

        if key in self.students:
            raise ValueError("Student already exists")

        student = {"name": name, "marks": marks}
        self.students[key] = student

        return student.copy()

    # Search for a student
    def get_student(self, name):
        name = self.validate_name(name)
        key = name.lower()

        student = self.students.get(key)

        if student is None:
            return None

        return student.copy()

    # Update student marks
    def update_marks(self, name, marks):
        name = self.validate_name(name)
        self.validate_marks(marks)

        key = name.lower()

        if key not in self.students:
            raise KeyError("Student not found")

        self.students[key]["marks"] = marks

        return self.students[key].copy()

    # Delete a student
    def delete_student(self, name):
        name = self.validate_name(name)
        key = name.lower()

        if key not in self.students:
            return False

        del self.students[key]
        return True

    # View all students
    def get_all_students(self):
        return [
            student.copy()
            for student in self.students.values()
        ]

    # Calculate average marks
    def calculate_average(self):
        if not self.students:
            return 0.0

        total_marks = sum(
            student["marks"]
            for student in self.students.values()
        )

        return total_marks / len(self.students)
