"""Student Record System for managing student details and reports."""

import json
import csv
from datetime import date, datetime, timedelta

FILE = "students.json"

print("==== STUDENT RECORD SYSTEM ====")

# Load student records
def load_students():
    """Load student records from the JSON file.

    Args:
        None

    Returns:
        dict: Dictionary containing student records.
              Returns an empty dictionary if the file does not exist.
    """
    try:
        with open(FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

# Save student records
def save_students(students):
    """Save student records to the JSON file.

    Args:
        students (dict): Dictionary containing student records.

    Returns:
        None
    """
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(students, f, indent=4)

# Add Student Details
def add_student(students):
    """Add a new student to the student records.

    Args:
        students (dict): Dictionary containing existing student records.

    Returns:
        None
    """
    name = input("Enter Student Name: ")

    # Check duplicate names and display all matching details
    found = False

    for roll_number, details in students.items():
        if details["name"].lower() == name.lower():

            if not found:
                print("\nDuplicate Student(s) Found:")
                found = True

            print("\nRoll Number:", roll_number)
            print("Name:", details["name"])
            print("Marks:", details["marks"])
            print("Joining Date (DD-MM-YYYY):", details["joining_date"])
            print("Leaving Date (DD-MM-YYYY):",
                  details["leaving_date"] or "Not Left")

    if found:
        print("\nAnother student with the same name exists.")
        choice = input("Do you want to add this student? (Y/N): ")

        if choice.lower() != "y":
            print("Student not added!")
            return

    # Automatically generate Roll Number
    if students:
        roll_number = str(max(int(r) for r in students.keys()) + 1)
    else:
        roll_number = "1"

    marks = float(input("Enter Student Marks: "))

    joining_date = date.today().strftime("%d-%m-%Y")
    leaving_date = None

    students[roll_number] = {
        "name": name,
        "marks": marks,
        "joining_date": joining_date,
        "leaving_date": leaving_date
    }

    save_students(students)

    print("\nStudent Added Successfully!")
    print("Roll Number:", roll_number)
    print("Joining Date (DD-MM-YYYY):", joining_date)

# View Student Details
def view_students(students):
    """Display all student records.

    Args:
        students (dict): Dictionary containing student records.

    Returns:
        None
    """
    if not students:
        print("No student records found!")
        return

    for roll_number, details in students.items():
        print("\nRoll Number:", roll_number)
        print("Name:", details["name"])
        print("Marks:", details["marks"])
        print("Joining Date (DD-MM-YYYY):",
              details.get("joining_date", "Not Available"))
        print("Leaving Date (DD-MM-YYYY):",
              details.get("leaving_date") or "Not Left")

# Search Student Details
def search_student(students):
    """Search for a student using the roll number.

    Args:
        students (dict): Dictionary containing student records.

    Returns:
        None
    """
    roll_number = input("Enter Roll Number to search: ")

    if roll_number in students:
        details = students[roll_number]

        print("Roll Number:", roll_number)
        print("Name:", details["name"])
        print("Marks:", details["marks"])
        print("Joining Date (DD-MM-YYYY):",
              details.get("joining_date", "Not Available"))
        print("Leaving Date (DD-MM-YYYY):",
              details.get("leaving_date") or "Not Left")

    else:
        print("Student not found!")

# Update Student Details
def update_student(students):
    """Update the joining date of a student.

    Args:
        students (dict): Dictionary containing student records.

    Returns:
        None
    """
    roll_number = input("Enter Roll Number: ")

    if roll_number in students:

        existing_date = students[roll_number].get("joining_date")

        if not existing_date:
            print("Joining Date: Not Available")
            return

        print("Current Joining Date (DD-MM-YYYY):", existing_date)

        today = date.today()
        yesterday = today - timedelta(days=1)

        current_date = datetime.strptime(
            existing_date,
            "%d-%m-%Y"
        ).date()

        if current_date == yesterday:
            joining_date = yesterday.strftime("%d-%m-%Y")
        else:
            joining_date = today.strftime("%d-%m-%Y")

        students[roll_number]["joining_date"] = joining_date

        save_students(students)

        print("Joining Date Updated Successfully!")
        print("Updated Joining Date (DD-MM-YYYY):",
              students[roll_number]["joining_date"])

    else:
        print("Student not found!")

# Delete Student Details
def delete_student(students):
    """Record the leaving date of a student.

    Args:
        students (dict): Dictionary containing student records.

    Returns:
        None
    """
    roll_number = input("Enter Roll Number to delete: ")

    if roll_number in students:
        if students[roll_number].get("leaving_date"):
            print("Student has already left!")
            return

        students[roll_number]["leaving_date"] = date.today().strftime("%d-%m-%Y")

        save_students(students)

        print("Student deleted successfully!")
        print("Leaving Date:", students[roll_number]["leaving_date"])

    else:
        print("Student not found!")

# Calculate Average
def calculate_average(students):
    """Calculate the average marks of active students.

    Args:
        students (dict): Dictionary containing student records.

    Returns:
        None
    """
    active_students = [
        student for student in students.values()
        if student.get("leaving_date") is None
    ]

    if not active_students:
        print("No active student records available!")
        return

    total = sum(student["marks"] for student in active_students)

    average = total / len(active_students)

    print("Total Active Students:", len(active_students))
    print("Average Marks:", round(average, 2))

# Student Joining and Leaving History Report
def student_history_report(students):
    """Generate a CSV report of student joining and leaving history.

    Args:
        students (dict): Dictionary containing student records.

    Returns:
        None
    """
    with open(
        "student_history.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as f:
        writer = csv.writer(f)

        # CSV Column Names
        writer.writerow(["Roll_No", "Name", "Joining_Date", "Leaving_Date"])

        for roll_number, details in students.items():
            writer.writerow([
                roll_number,
                details["name"],
                details.get("joining_date", "Not Available"),
                details.get("leaving_date") or "Not Left"
            ])

    print("Student History Report generated successfully!")
    print("File Name: student_history.csv")

# Students Starting With a Particular Letter
def search_by_starting_letter(students):
    """Find students whose names start with a given letter.

    Args:
        students (dict): Dictionary containing student records.

    Returns:
        None
    """
    letter = input("Enter Starting Letter: ").strip().lower()

    if not letter:
        print("Please enter a letter!")
        return

    found = False

    print("\n===== STUDENTS STARTING WITH", letter.upper(), "=====")

    for roll_number, details in students.items():

        if details["name"].lower().startswith(letter):

            print("\nRoll Number:", roll_number)
            print("Name:", details["name"])
            print("Marks:", details["marks"])

            found = True

    if not found:
        print("No students found with this starting letter!")

# Reports Menu
def reports_menu(students):
    """Display the student reports menu and handle user choices.

    Args:
        students (dict): Dictionary containing student records.

    Returns:
        None
    """
    while True:
        print("\n===== STUDENT REPORTS =====")
        print("1. Student Joining and Leaving History")
        print("2. Students Starting With a Letter")
        print("3. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            student_history_report(students)

        elif choice == "2":
            search_by_starting_letter(students)

        elif choice == "3":
            break

        else:
            print("Invalid choice!")

# Main Program
def main():
    """Run the main student record management system.

    Args:
        None

    Returns:
        None
    """
    students = load_students()

    while True:
        print("1. Add Student Details")
        print("2. View Students Details")
        print("3. Search Student Details")
        print("4. Update Student Details")
        print("5. Delete Student Details")
        print("6. Calculate Average")
        print("7. Reports")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            delete_student(students)

        elif choice == "6":
            calculate_average(students)

        elif choice == "7":
            reports_menu(students)

        elif choice == "8":
            print("Thank you for using Student Record System!")
            break

        else:
            print("Invalid choice! Please try again.")

# Call Main Function
if __name__ == "__main__":
    main()