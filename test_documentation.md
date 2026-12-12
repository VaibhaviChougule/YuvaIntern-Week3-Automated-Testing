# Week 3 – Automated Testing Documentation

## 1. Introduction

This document explains the automated testing process followed for the Student Management System developed using Python.

The main objective was to verify that the application functions correctly under normal conditions, handles invalid inputs safely, and produces the expected results.

Python's built-in `unittest` framework was used to write and execute automated tests.

The project contains 25 automated test cases, including unit tests and integration tests.

## 2. Testing Objectives

The main objectives of testing were:

- Verify that student records can be added successfully.
- Check that student information can be searched and retrieved.
- Verify that student marks can be updated correctly.
- Ensure that student records can be deleted.
- Test the calculation of average marks.
- Validate student names and marks.
- Check boundary conditions.
- Verify that invalid inputs raise appropriate exceptions.
- Confirm that different operations work together correctly.

## 3. Testing Framework and Methodology

**Framework:** Python unittest

**Testing approaches used:**

### A. Unit Testing

Unit testing checks individual methods separately to verify that each method performs its intended task.

For example:
- Testing student addition.
- Testing student search.
- Testing marks validation.
- Testing average calculation.

A total of 23 unit test methods were created.

### B. Integration Testing

Integration testing checks whether multiple methods work correctly together as part of a complete workflow.

For example, a student record is added, searched, updated, included in an average calculation, and then deleted.

A total of 2 integration test methods were created.

### C. Regression Testing

Regression testing was performed after improving the code to verify that existing functionality continued to work correctly.

The complete test suite was executed again after the code improvement.

All 25 tests passed.

## 4. Test Case Details

Test Case 1: Add a Student

- Expected Result: Student record is created successfully.

Test Case 2: Empty Student Name

- Expected Result: ValueError is raised.

Test Case 3: Marks Greater Than 100

- Expected Result: ValueError is raised.

Test Case 4: Negative Marks

- Expected Result: ValueError is raised.

Test Case 5: Text Entered as Marks

- Expected Result: ValueError is raised.

Test Case 6: Search Existing Student

- Expected Result: Correct student record is returned.

Test Case 7: Search Nonexistent Student

- Expected Result: None is returned.

Test Case 8: Update Student Marks

- Expected Result: Marks are updated successfully.

Test Case 9: Update Nonexistent Student

- Expected Result: KeyError is raised.

Test Case 10: Delete Existing Student

- Expected Result: Student is deleted successfully.

Test Case 11: Delete Nonexistent Student

- Expected Result: False is returned.

Test Case 12: View All Students

- Expected Result: All student records are returned.

Test Case 13: View Students When Empty

- Expected Result: An empty list is returned.

Test Case 14: Calculate Average Marks

- Expected Result: Correct average is returned.

Test Case 15: Calculate Average When Empty

- Expected Result: 0.0 is returned.

Test Case 16: Add Duplicate Student

- Expected Result: ValueError is raised.

Test Case 17: Name Containing Only Spaces

- Expected Result: ValueError is raised.

Test Case 18: Boolean Values Used as Marks

- Expected Result: ValueError is raised.

Test Case 19: Search Without Case Sensitivity

- Expected Result: Correct student record is returned.

Test Case 20: Invalid Marks During Update

- Expected Result: ValueError is raised, and existing marks remain unchanged.

Test Case 21: Boolean Value During Marks Update

- Expected Result: ValueError is raised, and existing marks remain unchanged.

Test Case 22: Duplicate Names With Different Letter Cases

- Expected Result: ValueError is raised.

Test Case 23: Boundary Marks (0 and 100)

- Expected Result: Both values are accepted.

## 5. Integration Test Cases

Two integration test methods were created.

### Test 1: Complete Student Management Workflow

This test verifies that multiple operations work together correctly.

Steps:
1. Add two student records.
2. Search for an existing student.
3. Update the student's marks.
4. Calculate the average marks.
5. Delete the student.
6. Verify that the deleted student cannot be found.

Expected result: All operations execute successfully and return the expected values.

### Test 2: Delete and View Students

This test verifies that deleting a student updates the collection correctly.

Steps:
1. Add two students.
2. Delete one student.
3. Retrieve all remaining student records.
4. Compare the result with the expected record.

Expected result: Only the student who was not deleted should remain.

## 6. Test-Driven Development (TDD) Demonstration

The project included an initial demonstration of the Test-Driven Development approach.

TDD generally follows three stages:

**RED:** Write a test before implementing the required functionality. The test initially fails.

**GREEN:** Write the implementation required to make the test pass.

**REFACTOR:** Improve the code while keeping the tests passing.

In this project, the initial test was created before the `StudentManager` class was implemented. It initially failed because the class was not yet available.

After implementing the class, the test passed successfully.

For subsequent features, tests and implementation were developed incrementally. Therefore, the project demonstrates the initial RED-to-GREEN process, followed by incremental testing and code improvement.

## 7. Test Execution Procedure

The tests were executed using the following command in the VS Code PowerShell terminal:

```powershell
python -m unittest discover -s tests -v
```

Explanation:

- `python` runs the Python interpreter.
- `-m unittest` runs the built-in unittest module.
- `discover` automatically searches for test files.
- `-s tests` specifies the tests folder.
- `-v` displays detailed test results.

## 8. Actual Testing Evidence

The final test execution was performed after the code-quality improvement.

**Actual command used:**

```powershell
python -m unittest discover -s tests -v
```

**Actual terminal result:**

```text
Ran 25 tests in 0.022s

OK
```

Interpretation:

- Total tests executed: 25
- Unit test methods: 23
- Integration test methods: 2
- Tests passed: 25
- Tests failed: 0
- Execution status: Successful

This result confirms that all automated tests passed during the final verification.

## 9. Code Review and Improvement

During the final code review, the return values of some methods were improved.

The `add_student()`, `get_student()`, and `update_marks()` methods were updated to return copies of student dictionaries instead of exposing the original stored dictionaries.

This helps prevent accidental modification of stored student records through returned values.

After this improvement, the complete test suite was executed again.

All 25 tests passed, confirming that the existing functionality remained correct.

## 10. Challenges Faced

Some of the challenges during development and testing included:

1. Understanding how to organize Python unit tests.
2. Learning how to use assertions to verify expected results.
3. Handling invalid marks and student names.
4. Preventing Boolean values from being accepted as integer marks.
5. Testing duplicate student records.
6. Understanding the difference between unit testing and integration testing.
7. Running automated test discovery from the correct project directory.
8. Understanding why Python creates the `__pycache__` folder.

These challenges helped improve practical understanding of Python testing and debugging.

## 11. Learning Outcomes

Through this project, I gained practical knowledge of:

- Writing automated tests using Python's unittest framework.
- Creating and organizing test classes and test methods.
- Using assertions such as `assertEqual()`, `assertTrue()`, `assertFalse()`, `assertIsNone()`, and `assertRaises()`.
- Testing normal, invalid, and boundary inputs.
- Understanding unit testing and integration testing.
- Handling exceptions using `ValueError` and `KeyError`.
- Performing regression testing after code improvements.
- Using automated test discovery.
- Understanding the RED and GREEN stages of TDD.
- Improving code quality through code review.

This project helped me understand that testing is not only about finding errors. It is also about verifying expected behaviour and improving software reliability.

## 12. Project Limitations

- Student records are stored in memory.
- There is no database or permanent file storage.
- The application does not include a graphical user interface.
- The project focuses on automated testing rather than building a complete student administration system.

## 13. Conclusion

The Week 3 project successfully demonstrates automated testing using Python.

A total of 25 automated tests were created, covering individual methods and complete workflows.

The final test execution showed that all 25 tests passed successfully.

The project improved practical understanding of test design, test execution, error handling, regression testing, integration testing, and basic Test-Driven Development.