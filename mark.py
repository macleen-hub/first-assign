# Student Marks System
# Developed by Mark Mungai ic211-0468/2024
# Student Marks System with Loop

while True:
    print("--- Student Marks System ---")

    # Subjects
    subjects = ["Mathematics", "English", "Kiswahili",
                "History", "Geography", "Biology"]

    # Loop through subjects
    for subject in subjects:
        marks = int(input(f"Enter marks for {subject}: "))

        if marks >= 70 and marks <= 100:
            grade = "A"
        elif marks >= 60 and marks <= 69:
            grade = "B"
        elif marks >= 50 and marks <= 59:
            grade = "C"
        elif marks >= 40 and marks <= 49:
            grade = "D"
        elif marks >= 1 and marks <= 39:
            grade = "FAIL"
        else:
            grade = "INVALID"

        print(f"{subject}: {grade}")

    # Asks if user wants to continue
    choice = input("Do you want to enter another student? (yes/no): ")

    if choice.lower() != "yes":
        print("Program ended.")
        break