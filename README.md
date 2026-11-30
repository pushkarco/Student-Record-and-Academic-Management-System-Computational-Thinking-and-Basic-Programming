# Student Record and Academic Management System — Computational Thinking and Basic Programming

A beginner-level, console-based Python prototype prepared for Unit 1. It demonstrates computational thinking, problem understanding, requirement analysis, algorithms, flowcharts, pseudocode, variables, data types, input/output, conditionals, loops and menu-driven programming.

## Features
- Add student information.
- Display all student records.
- Search for a student using roll number.
- Calculate average marks and display a grade.
- Display department, semester, named subject marks and attendance.
- Exit the application.

Each record contains roll number, student name, department, semester, subject names with their marks and attendance percentage. Records are held in memory while the program runs. This keeps the prototype aligned with the Unit 1 focus on computational thinking and basic programming rather than advanced storage or application features.

## Requirements
- Python 3.10 or later
- No third-party packages

## Run the menu-driven application
Open a terminal in the project root and run:

```bash
python Source_Code/student_record_system.py
```

## Run the standalone basic Python programs

```bash
python Source_Code/01_variables_and_data_types.py
python Source_Code/02_input_and_output.py
python Source_Code/03_conditional_statements.py
python Source_Code/04_loops.py
```

`Source_Code/basic_python_programs.py` contains reusable examples that are also used by the automated tests.

## Run tests

```bash
python -m unittest discover -s Tests -v
```

## Documentation
See `Documentation/` for the problem statement, requirement analysis, functional and non-functional requirements, algorithms, flowcharts, pseudocode, testing report, project documentation, assignment coverage and unit reflection.

## Screenshots
Run the program on your own computer and save screenshots in `Screenshots/`. Follow `Screenshots/SCREENSHOT_GUIDE.md`. Do not submit fabricated evidence.

## Grade scale assumption
The assignment does not specify grade boundaries. This prototype uses A+ (90–100), A (80–89.99), B (70–79.99), C (60–69.99), D (50–59.99) and F (below 50). Confirm the grade scale with your trainer if your institution uses a different scale.

## Limitation
Student records are not saved after the program exits. Persistent storage is outside this Unit 1 prototype's stated requirements and can be introduced in a later unit.
