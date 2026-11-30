# Testing Report

## Testing Methods
- **Dry-run testing:** manually trace the menu and calculations with known values.
- **Logical testing:** verify add, display, search, average and grade paths.
- **Boundary testing:** test marks and attendance at 0 and 100, plus values outside the allowed range.
- **Error correction:** verify that invalid numeric input, duplicate roll number and invalid menu choices are handled.
- **Output verification:** compare displayed average and grade with manual calculations.

## Test Cases
| ID | Test input / action | Expected result |
|---|---|---|
| TC-01 | Add a student with valid details | Student is added |
| TC-02 | Add an existing roll number | Duplicate record is rejected |
| TC-03 | Search for an existing roll number | Matching details are displayed |
| TC-04 | Search for an unknown roll number | Not-found message is displayed |
| TC-05 | Enter marks 70, 80, 90 | Average is 80.00 |
| TC-06 | Average 90 | Grade A+ |
| TC-07 | Average 50 | Grade D |
| TC-08 | Average 49.99 | Grade F |
| TC-09 | Enter mark -1 or 101 | Value is rejected |
| TC-10 | Enter attendance 0 or 100 | Value is accepted |
| TC-11 | Enter attendance 101 | Value is rejected |
| TC-12 | Enter semester 0 | Value is rejected |
| TC-13 | Display records when list is empty | Empty-list message appears |
| TC-14 | Enter invalid menu choice | Invalid-choice message appears; menu repeats |
| TC-15 | Select Exit | Application stops |
| TC-16 | Add two subjects with marks through menu | Both subject names and marks are stored and displayed |

## Dry Run: Average Calculation

Input marks: 70, 80, 90

- Total = 70 + 80 + 90 = 240
- Number of subjects = 3
- Average = 240 / 3 = 80.00
- Grade under the project's assumed scale = A

## Automated Test Results

Executed from the project root using:

```bash
python -m unittest discover -s Tests -v
```

**Verified result: 20 tests passed, 0 failures, 0 errors.** The tests cover calculation boundaries, record validation, duplicate roll numbers, search, display, menu operations, grade calculation and the standalone basic Python examples.

## Manual Screenshot Evidence

Capture screenshots of the running application on the submission computer and save them in the `Screenshots/` folder. The screenshot guide lists the recommended evidence. Automated tests do not replace the screenshots requested by the assignment.
