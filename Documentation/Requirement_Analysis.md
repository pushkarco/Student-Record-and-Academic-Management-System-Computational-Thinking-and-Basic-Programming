# Requirement Analysis Document

## 1. Purpose
Develop a simple, console-based program to maintain and view basic student academic records.

## 2. Data to be Maintained
| Data item | Description | Example |
|---|---|---|
| Roll number | Unique student identifier | 101 |
| Student name | Student's name | Aarav Patil |
| Department | Academic department | AI & Data Science |
| Semester | Current semester number | 1 |
| Subject marks | List of subject marks from 0 to 100 | 70, 80, 90 |
| Attendance | Attendance percentage from 0 to 100 | 85% |
| Average | Arithmetic mean of subject marks | 80.00 |
| Grade | Grade derived from average | A |

## 3. Functional Requirements
1. Add student information.
2. Display student records.
3. Search student details using roll number.
4. Calculate average marks.
5. Display grades.
6. Exit the application.

## 4. Non-Functional Requirements
- **Simplicity:** a small menu and clear prompts.
- **Ease of use:** numbered menu options and readable output.
- **Accuracy:** validated numeric ranges and arithmetic calculations.
- **Reliability:** handles invalid menu choices and invalid values without crashing.

## 5. Constraints and Assumptions
- The application is console-based.
- No third-party packages are required.
- Records are stored in memory only and are lost when the program exits.
- Roll numbers are unique within one program run.
- A subject mark must be between 0 and 100.
- Attendance is represented as a percentage between 0 and 100.
- Semester must be a whole number greater than or equal to 1.
- The assignment does not define grade boundaries. The project uses the grade scale documented in the README as an implementation assumption.
