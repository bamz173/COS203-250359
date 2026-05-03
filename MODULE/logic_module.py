# =============================================================
#  logic_module.py  —  Grade calculation and business rules
# =============================================================

def calculate_average(scores):
    """Return the arithmetic mean of a list of scores."""
    return sum(scores) / len(scores)


def determine_grade(average):
    """Map a numeric average to a letter grade (A–F)."""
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


def determine_remarks(grade):
    """Return a descriptive remark for the given letter grade."""
    remarks = {
        "A": "Excellent!  🎉",
        "B": "Good job!  👍",
        "C": "Satisfactory.  📚",
        "D": "Needs improvement.  ⚠️",
        "F": "Failed — please seek extra help.  ❌",
    }
    return remarks[grade]


def build_result(name, scores, average, grade, remarks):
    """Package all computed data into a single result dictionary."""
    return {
        "name":    name,
        "scores":  scores,
        "average": average,
        "grade":   grade,
        "remarks": remarks,
    }
