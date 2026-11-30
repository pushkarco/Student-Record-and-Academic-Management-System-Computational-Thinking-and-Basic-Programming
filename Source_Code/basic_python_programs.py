"""Small standalone examples for the Unit 1 basic Python requirements."""


def variables_and_data_types():
    student_name = "Aarav"       # str
    roll_number = 101            # int
    average_marks = 78.5         # float
    is_present = True            # bool
    return student_name, roll_number, average_marks, is_present


def input_and_output(input_fn=input, output_fn=print):
    name = input_fn("Enter your name: ").strip()
    output_fn(f"Welcome, {name}!")
    return name


def conditional_example(marks):
    if marks >= 40:
        return "Pass"
    return "Fail"


def loop_example(marks):
    """Return total and average using a loop."""
    total = 0.0
    for mark in marks:
        total += float(mark)
    average = total / len(marks) if marks else 0.0
    return total, average


if __name__ == "__main__":
    print("Variables and data types:", variables_and_data_types())
    print("Conditional example (marks=65):", conditional_example(65))
    print("Loop example:", loop_example([70, 80, 90]))
