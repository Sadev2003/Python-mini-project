#Custom exception
class InvalidMarks(Exception):
    """Raised when subject marks are outside 0 to 100"""
    pass


#File handling
def load_students(studentfile):
    students = []
    try:
        with open(studentfile, "r") as file:
            for line in file:
                data = line.strip().split(",")
                students.append({
                    "id": data[0],
                    "name": data[1],
                    "math": int(data[2]),
                    "science": int(data[3]),
                    "english": int(data[4])
                })
    except FileNotFoundError:
        pass
    return students


def save_student(studentfile, student):
    with open(studentfile, "a") as file:
        file.write(
            f"{student['id']},{student['name']},"
            f"{student['math']},{student['science']},{student['english']}\n"
        )


#Validation
def validate_sid(student_id):
    assert student_id.startswith("S") and student_id[1:].isdigit(), \
        "Student ID must be like S101"


def validate_marks(mark):
    if mark < 0 or mark > 100:
        raise InvalidMarks("Marks must be between 0 and 100")


#Calculations
def calculate_average(marks):
    return sum(marks) / len(marks)


def calculate_grade(avg):
    if avg >= 75:
        return "A"
    elif avg >= 65:
        return "B"
    elif avg >= 50:
        return "C"
    else:
        return "F"


#Recursive function 
def recursive_average(marks, index=0):
    if index == len(marks):
        return 0
    return (marks[index] + recursive_average(marks, index + 1))


#Lambda functions
haverage = lambda avgs: max(avgs)
laverage = lambda avgs: min(avgs)
