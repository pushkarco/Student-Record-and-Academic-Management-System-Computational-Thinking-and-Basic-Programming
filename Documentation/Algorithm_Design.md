# Algorithm Design Document

## Algorithm 1: Add Student
1. Start.
2. Ask for roll number, name, department and semester.
3. Check that text fields are not empty and semester is at least 1.
4. Ask for the number of subjects.
5. For each subject, input the subject name and its mark; validate that subject names are unique and marks are from 0 to 100.
6. Input attendance percentage and validate it from 0 to 100.
7. Check whether the roll number already exists.
8. If it exists, display an error; otherwise add the student record.
9. Display confirmation and stop.

## Algorithm 2: Search Student
1. Start.
2. Input the roll number to search.
3. Compare it with each stored roll number.
4. If a match is found, display the student details.
5. Otherwise display "Student record not found".
6. Stop.

## Algorithm 3: Calculate Grade
1. Start.
2. Receive the average mark.
3. Validate that the average is between 0 and 100.
4. If average is 90 or above, assign A+.
5. Else if average is 80 or above, assign A.
6. Else if average is 70 or above, assign B.
7. Else if average is 60 or above, assign C.
8. Else if average is 50 or above, assign D.
9. Otherwise assign F.
10. Display the grade and stop.

## Algorithm 4: Calculate Average
1. Start.
2. Set total to zero.
3. Add every subject mark to total.
4. Count the number of marks.
5. Divide total by the number of marks.
6. Return the average and stop.

## Algorithm 5: Display Student Records
1. Start.
2. Check whether the record list is empty.
3. If empty, display a message.
4. Otherwise display each student's details, average and grade.
5. Stop.

## Algorithm 6: Display Menu
1. Start the menu loop.
2. Display all five menu options.
3. Read the user's choice.
4. Call the matching operation for choices 1–4.
5. For choice 5, call the exit operation.
6. For any other choice, display an invalid-choice message.
7. Repeat until the user selects Exit.

## Algorithm 7: Exit System
1. Start.
2. Display the exit confirmation message.
3. End the menu loop.
4. Stop the application.
