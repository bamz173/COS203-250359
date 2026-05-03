# input_module.py

def get_student_name():
    return input("Enter student name: ")

def get_scores():
    num = int(input("Enter number of subjects: "))
    scores = []
    for i in range(num):
        score = float(input(f"Enter score for subject {i + 1}: "))
        scores.append(score)
    return scores