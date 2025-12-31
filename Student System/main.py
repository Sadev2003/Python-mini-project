from utils import (
    load_students,
    save_student,
    validate_sid,
    validate_marks,
    calculate_average,
    calculate_grade,
    recursive_average,
    haverage,
    laverage,
    InvalidMarks
)

FILE_NAME = "students.txt"


def add_student():
    try:
        student_id = input("Enter Student ID: ")
        validate_sid(student_id)

        name = input("Enter Student Name: ")

        math = int(input("Enter Math marks: "))
        science = int(input("Enter Science marks: "))
        english = int(input("Enter English marks: "))

        validate_marks(math)
        validate_marks(science)
        validate_marks(english)

        students = load_students(FILE_NAME)
        for s in students:
            if s["id"] == student_id:
                print("Student ID already exists.")
                return

        student = {
            "id": student_id,
            "name": name,
            "math": math,
            "science": science,
            "english": english
        }

        save_student(FILE_NAME, student)
        print("Student added successfully.")

    except InvalidMarks as e:
        print(e)
    except AssertionError as e:
        print(e)
    except ValueError:
        print("Marks must be numeric values.")


def view_students():
    students = load_students(FILE_NAME)
    if not students:
        print("No records found.")
        return

    for s in students:
        marks = [s["math"], s["science"], s["english"]]
        avg = calculate_average(marks)
        grade = calculate_grade(avg)
        print(f"{s['id']} | {s['name']} | Avg: {avg:.2f} | Grade: {grade}")


def search_student():
    sid = input("Enter Student ID: ")
    students = load_students(FILE_NAME)

    for s in students:
        if s["id"] == sid:
            marks = [s["math"], s["science"], s["english"]]
            avg = calculate_average(marks)
            grade = calculate_grade(avg)
            print("ID:", s["id"])
            print("Name:", s["name"])
            print("Math:", s["math"])
            print("Science:", s["science"])
            print("English:", s["english"])
            print("Average:", round(avg, 2))
            print("Grade:", grade)
            return

    print("Student not found.")


def class_statistics():
    students = load_students(FILE_NAME)
    if not students:
        print("No data available.")
        return

    averages = []
    for s in students:
        marks = [s["math"], s["science"], s["english"]]
        avg = recursive_average(marks) / len(marks)
        averages.append(avg)

    print("Class Average:", round(sum(averages) / len(averages), 2))
    print("Highest Average:", round(haverage(averages), 2))
    print("Lowest Average:", round(laverage(averages), 2))


def main():
    while True:
        print("\n    Student Information System    ")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Class Statistics")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            class_statistics()
        elif choice == "5":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
