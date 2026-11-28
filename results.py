"""Score calculation and grading logic."""

SUBJECTS = ["Mathematics", "English", "Physics", "Chemistry", "Biology"]

# (minimum average, grade, remark) - checked from highest to lowest
GRADE_SCALE = [
    (70, "A", "Excellent"),
    (60, "B", "Very Good"),
    (50, "C", "Good"),
    (40, "D", "Pass"),
    (0, "F", "Fail"),
]


def total_score(student):
    return sum(student.scores.values())


def average_score(student):
    """Average across recorded subjects (0 if none recorded)."""
    if not student.scores:
        return 0.0
    return total_score(student) / len(student.scores)


def assign_grade(average):
    for minimum, grade, _ in GRADE_SCALE:
        if average >= minimum:
            return grade
    return "F"


def grade_remark(grade):
    for _, g, remark in GRADE_SCALE:
        if g == grade:
            return remark
    return ""


def has_complete_results(student):
    """True if the student has a score for every subject in SUBJECTS."""
    return all(sub in student.scores for sub in SUBJECTS)


def sort_by_average(students, descending=True):
    return sorted(students, key=average_score, reverse=descending)


def sort_by_name(students):
    return sorted(students, key=lambda s: s.name.lower())
