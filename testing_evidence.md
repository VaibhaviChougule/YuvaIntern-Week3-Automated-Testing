# Week 3 – Automated Testing Evidence

## 1. Overview

This document provides evidence of the automated testing performed for the Student Management System.

Python's built-in `unittest` framework was used to execute the test cases.

## 2. Testing Command

The following command was executed in the VS Code PowerShell terminal:

```powershell
python -m unittest discover -s tests -v
```

This command automatically discovers and runs the test files inside the tests folder.

## 3. Final Test Execution Result

The complete test suite was executed after the final code improvement.

**Actual terminal output:**

```text
Ran 25 tests in 0.022s

OK
```

## 4. Test Execution Summary

- Total automated tests executed: 25
- Unit test methods: 23
- Integration test methods: 2
- Passed tests: 25
- Failed tests: 0
- Final execution status: Successful

## 5. Initial TDD Testing Evidence

During the initial development, the first test was written before implementing the `StudentManager` class.

The initial test failed because the required class was not yet available.

This demonstrated the RED stage of Test-Driven Development.

After implementing the required class, the test passed, demonstrating the GREEN stage.

Further features were developed and tested incrementally.

## 6. Regression Testing Evidence

After improving the code to return copies of student records, the complete test suite was executed again.

All 25 tests passed successfully.

This confirmed that the code improvement did not break the existing functionality.

## 7. Conclusion

The final test execution successfully completed all 25 automated tests without failures.

The testing evidence demonstrates the use of automated testing, test discovery, initial TDD practice, and regression testing in the project.