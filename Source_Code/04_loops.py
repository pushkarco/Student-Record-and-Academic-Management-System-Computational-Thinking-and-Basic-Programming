"""Program 4: demonstrate a for loop and average calculation."""
number_of_subjects = int(input("Enter number of subjects: "))
if number_of_subjects <= 0:
    print("Number of subjects must be greater than zero.")
else:
    total = 0.0
    for subject_number in range(1, number_of_subjects + 1):
        mark = float(input(f"Enter marks for subject {subject_number}: "))
        total += mark
    average = total / number_of_subjects
    print(f"Total Marks: {total:.2f}")
    print(f"Average Marks: {average:.2f}")
