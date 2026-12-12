# Student Management System – Automated Testing

## 1. Project Overview

The Student Management System is a Python-based application developed to demonstrate automated software testing.

It uses a Python class named `StudentManager` to manage student records and their marks. The project focuses on writing and executing automated tests to verify the correctness, reliability, and quality of Python code.

The application uses Python's built-in `unittest` framework. No external libraries or datasets are required.

## 2. Technologies Used

- Python 3
- unittest testing framework
- Visual Studio Code
- Windows PowerShell

## 3. Project Features

The StudentManager module supports:

1. Adding student records.
2. Searching for students.
3. Updating student marks.
4. Deleting student records.
5. Viewing all student records.
6. Calculating average marks.
7. Validating student names.
8. Validating marks between 0 and 100.
9. Preventing duplicate student names.
10. Handling invalid inputs and missing records.

## 4. Project Structure

```text
week3_automated testing/
│
├── student_manager.py
├── README.md
│
└── tests/
    ├── test_student_manager.py
    └── test_student_integration.py
```

## 5. How to Run the Project

### Step 1: Open the project folder

Open the project folder in Visual Studio Code.

### Step 2: Open the terminal

Select Terminal → New Terminal.

### Step 3: Run the automated tests

Execute the following command:

```powershell
python -m unittest discover -s tests -v
```

This command automatically discovers and executes the test files inside the `tests` folder.

## 6. Testing Summary

The project contains 25 automated test cases:

- 23 unit tests.
- 2 integration tests.

The tests cover normal operations, boundary conditions, invalid inputs, error handling, and complete student management workflows.

## 7. Test Execution Result

The final test execution completed successfully.

```text
Ran 25 tests in 0.022s

OK
```

All 25 automated tests passed successfully.

## 8. Testing Framework

Python's built-in `unittest` framework was used to create and execute automated tests.

Assertions such as `assertEqual()`, `assertTrue()`, `assertFalse()`, `assertIsNone()`, and `assertRaises()` were used to verify expected results and exception handling.

## 9. Project Limitations

- Student records are stored in memory.
- Records are not permanently saved in a database or file.
- The project does not include a graphical user interface.
- Student records reset when a new StudentManager object is created.

## 10. Conclusion

This project demonstrates the importance of automated testing in Python application development. It helped develop practical knowledge of unit testing, integration testing, test discovery, input validation, exception handling, boundary testing, and regression testing.