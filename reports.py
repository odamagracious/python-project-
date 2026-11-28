"""Report generation: report cards, class lists, statistics, file export."""
import os
from datetime import datetime

import results

REPORT_DIR = "reports"
LINE = "=" * 70


def report_card(student):
    lines = [LINE, "STUDENT REPORT CARD".center(70), LINE,
             f"Name   : {student.name}",
             f"ID     : {student.student_id}",
             f"Class  : {student.class_name}",
             f"Gender : {student.gender}",
             f"DOB    : {student.dob}",
             "-" * 70, f"{'Subject':<25}{'Score':>10}", "-" * 70]
    for subject, score in student.scores.items():
        lines.append(f"{subject:<25}{score:>10.1f}")
    avg = results.average_score(student)
    grade = results.assign_grade(avg)
    lines += ["-" * 70,
              f"Total   : {results.total_score(student):.1f}",
              f"Average : {avg:.2f}",
              f"Grade   : {grade} ({results.grade_remark(grade)})",
              f"Result entered: {student.date_entered or 'N/A'}", LINE]
    return "\n".join(lines)


def class_list(students):
    lines = [f"{'ID':<12}{'Name':<25}{'Total':>8}{'Average':>10}{'Grade':>7}", "-" * 62]
    for s in students:
        avg = results.average_score(s)
        lines.append(f"{s.student_id:<12}{s.name:<25}{results.total_score(s):>8.1f}"
                     f"{avg:>10.2f}{results.assign_grade(avg):>7}")
    return "\n".join(lines)


def class_statistics(students):
    """Return a text block, or a message if there is no score data."""
    scored = [s for s in students if s.scores]
    if not scored:
        return "No scores recorded yet."
    all_scores = [(score, sub, s.name) for s in scored for sub, score in s.scores.items()]
    high = max(all_scores)
    low = min(all_scores)
    averages = [results.average_score(s) for s in scored]
    best = max(scored, key=results.average_score)
    return "\n".join([
        f"Students with scores : {len(scored)}",
        f"Highest score        : {high[0]:.1f} ({high[2]}, {high[1]})",
        f"Lowest score         : {low[0]:.1f} ({low[2]}, {low[1]})",
        f"Class average        : {sum(averages) / len(averages):.2f}",
        f"Top student          : {best.name} ({results.average_score(best):.2f})",
    ])


def full_report(students):
    ranked = results.sort_by_average(students)
    header = f"{LINE}\nCLASS RESULT REPORT - generated {datetime.now():%Y-%m-%d %H:%M}\n{LINE}"
    return "\n".join([header, class_list(ranked), "", "CLASS STATISTICS", "-" * 62,
                      class_statistics(students)])


def save_report(text, filename=None):
    """Save report text to the reports folder. Returns the path, or None on failure."""
    filename = filename or f"report_{datetime.now():%Y%m%d_%H%M%S}.txt"
    try:
        os.makedirs(REPORT_DIR, exist_ok=True)
        path = os.path.join(REPORT_DIR, filename)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return path
    except OSError as err:
        print(f"Could not save report: {err}")
        return None
