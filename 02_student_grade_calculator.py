def calculate_average(marks):
    return sum(marks) / len(marks)


def assign_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


marks = []

print("STUDENT GRADE CALCULATOR")

for i in range(5):
    mark = float(input("Enter marks for subject " + str(i + 1) + ": "))

    if mark < 0 or mark > 100:
        print("Invalid marks! Enter marks between 0 and 100.")
        raise SystemExit

    marks.append(mark)

average = calculate_average(marks)
grade = assign_grade(average)

print("\nTotal Marks:", sum(marks))
print("Average Marks:", average)
print("Grade:", grade)
