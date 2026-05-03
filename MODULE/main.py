# main.py

import input_module
import logic_module
import output_module

def main():
    name = input_module.get_student_name()
    scores = input_module.get_scores()
    average = logic_module.calculate_average(scores)
    grade = logic_module.get_grade(average)
    output_module.display_result(name, average, grade)

main()