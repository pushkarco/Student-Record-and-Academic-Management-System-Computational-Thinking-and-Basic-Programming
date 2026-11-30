"""Unit 1: console-based Student Record and Academic Management System.

Records are stored in memory for the duration of the program. This keeps the
prototype aligned with the Unit 1 focus on computational thinking and basic
Python programming rather than advanced storage or application features.
"""


def calculate_average(marks):
    """Return the arithmetic mean of a non-empty list of marks."""
    if not marks:
        raise ValueError("At least one subject mark is required.")
    numeric_marks = [float(mark) for mark in marks]
    if any(mark < 0 or mark > 100 for mark in numeric_marks):
        raise ValueError("Marks must be between 0 and 100.")
    return sum(numeric_marks) / len(numeric_marks)


def calculate_grade(average):
    """Convert an average mark to a grade using the documented project scale."""
    average = float(average)
    if not 0 <= average <= 100:
        raise ValueError("Average must be between 0 and 100.")
    if average >= 90:
        return "A+"
    if average >= 80:
        return "A"
    if average >= 70:
        return "B"
    if average >= 60:
        return "C"
    if average >= 50:
        return "D"
    return "F"


def add_student(records, student):
    """Add one student dictionary; roll numbers must be unique."""
    required = ["roll_number", "name", "department", "semester", "subjects", "marks", "attendance"]
    missing = [field for field in required if field not in student]
    if missing:
        raise ValueError("Missing student fields: " + ", ".join(missing))

    roll_number = str(student["roll_number"]).strip()
    name = str(student["name"]).strip()
    department = str(student["department"]).strip()
    if not roll_number or not name or not department:
        raise ValueError("Roll number, name and department cannot be empty.")
    if any(str(item["roll_number"]).casefold() == roll_number.casefold() for item in records):
        raise ValueError("A student with this roll number already exists.")

    semester = int(student["semester"])
    if semester < 1:
        raise ValueError("Semester must be 1 or greater.")
    subjects = [str(subject).strip() for subject in student["subjects"]]
    if not subjects or any(not subject for subject in subjects):
        raise ValueError("At least one non-empty subject name is required.")
    if len(set(subject.casefold() for subject in subjects)) != len(subjects):
        raise ValueError("Subject names must be unique for this student.")
    marks = [float(mark) for mark in student["marks"]]
    if len(subjects) != len(marks):
        raise ValueError("Each subject must have exactly one mark.")
    calculate_average(marks)
    attendance = float(student["attendance"])
    if not 0 <= attendance <= 100:
        raise ValueError("Attendance must be between 0 and 100.")

    clean_student = {
        "roll_number": roll_number,
        "name": name,
        "department": department,
        "semester": semester,
        "subjects": subjects,
        "marks": marks,
        "attendance": attendance,
    }
    records.append(clean_student)
    return clean_student


def search_student(records, roll_number):
    """Return the matching student, or None when no record is found."""
    target = str(roll_number).strip().casefold()
    for student in records:
        if student["roll_number"].casefold() == target:
            return student
    return None


def format_student(student):
    """Format one student record for console display."""
    average = calculate_average(student["marks"])
    grade = calculate_grade(average)
    marks_text = ", ".join(
        f"{subject}: {mark:.2f}"
        for subject, mark in zip(student["subjects"], student["marks"])
    )
    return (
        f"Roll Number: {student['roll_number']} | Name: {student['name']} | "
        f"Department: {student['department']} | Semester: {student['semester']} | "
        f"Marks: [{marks_text}] | Average: {average:.2f} | Grade: {grade} | "
        f"Attendance: {student['attendance']:.2f}%"
    )


def display_students(records):
    """Return a list of formatted student records."""
    return [format_student(student) for student in records]


def _read_non_empty(prompt, input_fn, output_fn):
    while True:
        value = input_fn(prompt).strip()
        if value:
            return value
        output_fn("This field cannot be empty. Please try again.")


def _read_integer(prompt, input_fn, output_fn, minimum=None):
    while True:
        raw = input_fn(prompt).strip()
        try:
            value = int(raw)
            if minimum is not None and value < minimum:
                output_fn(f"Enter a number greater than or equal to {minimum}.")
                continue
            return value
        except ValueError:
            output_fn("Invalid input. Please enter a whole number.")


def _read_number(prompt, input_fn, output_fn, minimum=0, maximum=100):
    while True:
        raw = input_fn(prompt).strip()
        try:
            value = float(raw)
            if not minimum <= value <= maximum:
                output_fn(f"Enter a value between {minimum} and {maximum}.")
                continue
            return value
        except ValueError:
            output_fn("Invalid input. Please enter a number.")


def add_student_from_input(records, input_fn=input, output_fn=print):
    """Collect validated details from the user and append one student."""
    roll_number = _read_non_empty("Enter roll number: ", input_fn, output_fn)
    name = _read_non_empty("Enter student name: ", input_fn, output_fn)
    department = _read_non_empty("Enter department: ", input_fn, output_fn)
    semester = _read_integer("Enter semester: ", input_fn, output_fn, minimum=1)
    subject_count = _read_integer("Enter number of subjects: ", input_fn, output_fn, minimum=1)
    subjects = []
    marks = []
    for index in range(subject_count):
        subject_name = _read_non_empty(f"Enter name of subject {index + 1}: ", input_fn, output_fn)
        while subject_name.casefold() in [item.casefold() for item in subjects]:
            output_fn("This subject has already been entered. Enter a different subject name.")
            subject_name = _read_non_empty(f"Enter name of subject {index + 1}: ", input_fn, output_fn)
        mark = _read_number(f"Enter marks for {subject_name} (0-100): ", input_fn, output_fn)
        subjects.append(subject_name)
        marks.append(mark)
    attendance = _read_number("Enter attendance percentage (0-100): ", input_fn, output_fn)
    return add_student(records, {
        "roll_number": roll_number,
        "name": name,
        "department": department,
        "semester": semester,
        "subjects": subjects,
        "marks": marks,
        "attendance": attendance,
    })


def display_menu(output_fn=print):
    """Display the main menu."""
    output_fn("\n===== STUDENT RECORD AND ACADEMIC MANAGEMENT SYSTEM =====")
    output_fn("1. Add Student Information")
    output_fn("2. Display Student Records")
    output_fn("3. Search Student Details")
    output_fn("4. Calculate Average Marks and Display Grade")
    output_fn("5. Exit")


def run_application(records=None, input_fn=input, output_fn=print):
    """Run the menu-driven program. A records list may be supplied for testing."""
    if records is None:
        records = []
    while True:
        display_menu(output_fn)
        choice = input_fn("Enter your choice (1-5): ").strip()
        if choice == "1":
            try:
                student = add_student_from_input(records, input_fn, output_fn)
                output_fn(f"Student {student['roll_number']} added successfully.")
            except ValueError as error:
                output_fn(f"Unable to add student: {error}")
        elif choice == "2":
            if not records:
                output_fn("No student records available.")
            else:
                output_fn("\n--- Student Records ---")
                for line in display_students(records):
                    output_fn(line)
        elif choice == "3":
            roll_number = _read_non_empty("Enter roll number to search: ", input_fn, output_fn)
            student = search_student(records, roll_number)
            if student is None:
                output_fn("Student record not found.")
            else:
                output_fn(format_student(student))
        elif choice == "4":
            roll_number = _read_non_empty("Enter roll number: ", input_fn, output_fn)
            student = search_student(records, roll_number)
            if student is None:
                output_fn("Student record not found.")
            else:
                average = calculate_average(student["marks"])
                grade = calculate_grade(average)
                output_fn(f"Average Marks: {average:.2f}")
                output_fn(f"Grade: {grade}")
        elif choice == "5":
            output_fn("Exiting application. Thank you.")
            break
        else:
            output_fn("Invalid choice. Please select a number from 1 to 5.")
    return records


if __name__ == "__main__":
    run_application()
