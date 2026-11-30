"""Program 3: demonstrate if-else conditional statements."""
marks = float(input("Enter marks (0-100): "))
if 0 <= marks <= 100:
    if marks >= 40:
        print("Result: Pass")
    else:
        print("Result: Fail")
else:
    print("Invalid marks. Enter a value from 0 to 100.")
