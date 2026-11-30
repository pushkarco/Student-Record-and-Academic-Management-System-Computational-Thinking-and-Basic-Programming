# Project Documentation

## Project Overview
The Student Record and Academic Management System is a basic console application developed using Python. It demonstrates a structured approach to solving a simple academic record problem.

## Program Modules
- `Source_Code/basic_python_programs.py`: demonstrates variables, data types, input/output, conditions and loops.
- `Source_Code/student_record_system.py`: contains the student record data structure, validation, average and grade calculations, search, display and menu loop.

## Data Structure
A Python list stores student records. Each record is a dictionary with roll number, name, department, semester, list of subject marks and attendance percentage. The choice of a list and dictionaries makes the small prototype easy to understand.

## Main Calculations
Average marks are calculated by dividing the sum of subject marks by the number of subjects. Grades are assigned using the scale described in the README and Requirement Analysis documents.

## Program Flow
The application repeatedly displays a menu. The user selects an operation. The program performs that operation and returns to the menu until Exit is selected.

## Validation
The program rejects duplicate roll numbers, empty identity fields, semester values below 1, marks outside 0–100 and attendance percentages outside 0–100. Invalid menu options are handled with a message.

## Limitations
Records exist only during one execution of the program. When the application closes, the records are not saved. Persistent storage is not required by the Unit 1 brief and is intentionally left for later development.
