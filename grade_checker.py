# Grade Checker - Single File with Functions

def get_student_name():
    return input("Enter student name: ")

def get_scores():
    num = int(input("Enter number of subjects: "))
    scores = []
    for i in range(num):
        score = float(input(f"Enter score for subject {i + 1}: "))
        scores.append(score)
    return scores

def calculate_average(scores):
    return sum(scores) / len(scores)

def get_grade(average):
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

def display_result(name, average, grade):
    print(f"\nStudent: {name}")
    print(f"Average: {average:.2f}")
    print(f"Grade:   {grade}")

def main():
    name = get_student_name()
    scores = get_scores()
    average = calculate_average(scores)
    grade = get_grade(average)
    display_result(name, average, grade)

main()