import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "Source_Code"))

from student_record_system import (
    add_student, calculate_average, calculate_grade, display_students,
    format_student, run_application, search_student,
)
from basic_python_programs import (
    conditional_example, input_and_output, loop_example, variables_and_data_types
)


class StudentRecordSystemTests(unittest.TestCase):
    def setUp(self):
        self.records = []
        add_student(self.records, {
            "roll_number": "101", "name": "Aarav", "department": "AIDS",
            "semester": 1, "subjects": ["Maths", "Physics", "Chemistry"], "marks": [70, 80, 90], "attendance": 85,
        })

    def test_average_calculation(self):
        self.assertAlmostEqual(calculate_average([70, 80, 90]), 80.0)

    def test_empty_average_rejected(self):
        with self.assertRaises(ValueError):
            calculate_average([])

    def test_marks_below_zero_rejected(self):
        with self.assertRaises(ValueError):
            calculate_average([-1, 50])

    def test_marks_above_100_rejected(self):
        with self.assertRaises(ValueError):
            calculate_average([50, 101])

    def test_grade_boundaries(self):
        self.assertEqual(calculate_grade(90), "A+")
        self.assertEqual(calculate_grade(80), "A")
        self.assertEqual(calculate_grade(70), "B")
        self.assertEqual(calculate_grade(60), "C")
        self.assertEqual(calculate_grade(50), "D")
        self.assertEqual(calculate_grade(49.99), "F")

    def test_grade_out_of_range_rejected(self):
        with self.assertRaises(ValueError):
            calculate_grade(101)

    def test_add_student(self):
        student = search_student(self.records, "101")
        self.assertEqual(student["name"], "Aarav")
        self.assertEqual(len(self.records), 1)

    def test_duplicate_roll_number_rejected_case_insensitive(self):
        with self.assertRaises(ValueError):
            add_student(self.records, {
                "roll_number": "101", "name": "Other", "department": "CS",
                "semester": 1, "subjects": ["Maths"], "marks": [60], "attendance": 75,
            })

    def test_search_found(self):
        self.assertIsNotNone(search_student(self.records, "101"))

    def test_search_not_found(self):
        self.assertIsNone(search_student(self.records, "999"))

    def test_display_records(self):
        result = display_students(self.records)
        self.assertEqual(len(result), 1)
        self.assertIn("Aarav", result[0])
        self.assertIn("Grade: A", result[0])
        self.assertIn("Maths: 70.00", result[0])

    def test_attendance_upper_boundary(self):
        record = {
            "roll_number": "102", "name": "Meera", "department": "AIDS",
            "semester": 2, "subjects": ["Maths"], "marks": [100], "attendance": 100,
        }
        add_student(self.records, record)
        self.assertEqual(self.records[-1]["attendance"], 100)

    def test_attendance_out_of_range_rejected(self):
        with self.assertRaises(ValueError):
            add_student(self.records, {
                "roll_number": "103", "name": "Test", "department": "AIDS",
                "semester": 1, "subjects": ["Maths"], "marks": [50], "attendance": 101,
            })

    def test_semester_zero_rejected(self):
        with self.assertRaises(ValueError):
            add_student(self.records, {
                "roll_number": "104", "name": "Test", "department": "AIDS",
                "semester": 0, "subjects": ["Maths"], "marks": [50], "attendance": 80,
            })

    def test_basic_data_types(self):
        values = variables_and_data_types()
        self.assertIsInstance(values[0], str)
        self.assertIsInstance(values[1], int)
        self.assertIsInstance(values[2], float)
        self.assertIsInstance(values[3], bool)

    def test_conditional_example(self):
        self.assertEqual(conditional_example(40), "Pass")
        self.assertEqual(conditional_example(39), "Fail")

    def test_loop_example(self):
        total, average = loop_example([70, 80, 90])
        self.assertEqual(total, 240)
        self.assertEqual(average, 80)

    def test_menu_add_display_search_average_and_exit(self):
        inputs = iter([
            "1", "102", "Meera", "AIDS", "2", "2", "Maths", "88", "Physics", "92", "91",
            "2", "3", "102", "4", "102", "5"
        ])
        messages = []
        records = []
        run_application(records, input_fn=lambda prompt: next(inputs), output_fn=messages.append)
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["subjects"], ["Maths", "Physics"])
        self.assertTrue(any("added successfully" in line for line in messages))
        self.assertTrue(any("Meera" in line and "Maths: 88.00" in line for line in messages))
        self.assertTrue(any("Average Marks: 90.00" in line for line in messages))
        self.assertTrue(any("Grade: A+" in line for line in messages))

    def test_display_empty_records(self):
        messages = []
        choices = iter(["2", "5"])
        run_application([], input_fn=lambda prompt: next(choices), output_fn=messages.append)
        self.assertTrue(any("No student records available" in line for line in messages))

    def test_input_output_example(self):
        messages = []
        result = input_and_output(input_fn=lambda prompt: "  Meera  ", output_fn=messages.append)
        self.assertEqual(result, "Meera")
        self.assertEqual(messages, ["Welcome, Meera!"])

    def test_invalid_numeric_inputs_are_reprompted(self):
        inputs = iter([
            "1", "105", "Riya", "AIDS", "abc", "1", "0", "1",
            "Maths", "not-a-number", "101", "75", "nan", "88", "5"
        ])
        messages = []
        records = []
        run_application(records, input_fn=lambda prompt: next(inputs), output_fn=messages.append)
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["marks"], [75.0])
        self.assertEqual(records[0]["attendance"], 88.0)
        self.assertTrue(any("whole number" in line for line in messages))
        self.assertTrue(any("Invalid input. Please enter a number." in line for line in messages))
        self.assertTrue(any("between 0 and 100" in line for line in messages))

    def test_menu_exit(self):
        choices = iter(["5"])
        messages = []
        run_application([], input_fn=lambda prompt: next(choices), output_fn=messages.append)
        self.assertTrue(any("Exiting application" in message for message in messages))

    def test_menu_invalid_choice_then_exit(self):
        choices = iter(["9", "5"])
        messages = []
        run_application([], input_fn=lambda prompt: next(choices), output_fn=messages.append)
        self.assertTrue(any("Invalid choice" in message for message in messages))


if __name__ == "__main__":
    unittest.main(verbosity=2)
