# Pseudocode Document

## 1. Add Student
```text
BEGIN
  INPUT roll_number, name, department, semester
  IF any required text field is empty OR semester < 1 THEN
      DISPLAY validation message
      RETURN
  END IF
  IF roll_number already exists THEN
      DISPLAY duplicate roll number message
      RETURN
  END IF
  INPUT number_of_subjects
  IF number_of_subjects < 1 THEN DISPLAY error and RETURN
  FOR each subject from 1 to number_of_subjects
      INPUT subject_name
      WHILE subject_name is empty OR already entered
          DISPLAY duplicate or empty subject message
          INPUT subject_name again
      END WHILE
      INPUT marks
      WHILE marks < 0 OR marks > 100
          DISPLAY invalid marks message
          INPUT marks again
      END WHILE
  END FOR
  INPUT attendance_percentage
  WHILE attendance_percentage < 0 OR attendance_percentage > 100
      DISPLAY invalid attendance message
      INPUT attendance_percentage again
  END WHILE
  STORE student information, subject names and marks in records list
  DISPLAY success message
END
```

## 2. Search Student
```text
BEGIN
  INPUT roll_number_to_search
  SET found = FALSE
  FOR each student in records
      IF student.roll_number = roll_number_to_search THEN
          DISPLAY student details
          SET found = TRUE
          BREAK
      END IF
  END FOR
  IF found = FALSE THEN DISPLAY "Student record not found"
END
```

## 3. Calculate Average
```text
BEGIN
  SET total = 0
  SET count = number of subject marks
  FOR each mark in marks
      SET total = total + mark
  END FOR
  IF count = 0 THEN DISPLAY error
  ELSE SET average = total / count
  RETURN average
END
```

## 4. Grade Calculation
```text
BEGIN
  INPUT average
  IF average < 0 OR average > 100 THEN
      DISPLAY invalid average
  ELSE IF average >= 90 THEN grade = "A+"
  ELSE IF average >= 80 THEN grade = "A"
  ELSE IF average >= 70 THEN grade = "B"
  ELSE IF average >= 60 THEN grade = "C"
  ELSE IF average >= 50 THEN grade = "D"
  ELSE grade = "F"
  DISPLAY grade
END
```

## 5. Display Student Records
```text
BEGIN
  IF records list is empty THEN
      DISPLAY "No student records available"
  ELSE
      FOR each student in records
          CALCULATE average from student marks
          CALCULATE grade from average
          DISPLAY roll number, name, department, semester,
                  marks, average, grade and attendance
      END FOR
  END IF
END
```

## 6. Display Menu
```text
BEGIN
  REPEAT
      DISPLAY menu options 1 to 5
      INPUT choice
      IF choice = 1 THEN CALL Add Student
      ELSE IF choice = 2 THEN CALL Display Student Records
      ELSE IF choice = 3 THEN CALL Search Student
      ELSE IF choice = 4 THEN CALL Calculate Average and Grade
      ELSE IF choice = 5 THEN CALL Exit System
      ELSE DISPLAY "Invalid choice"
  UNTIL choice = 5
END
```

## 7. Exit System
```text
BEGIN
  DISPLAY "Exiting application. Thank you."
  STOP menu loop
END
```
