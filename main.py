"""Student Result Management System - entry point and menu."""
import results
import reports
import storage
from student import Student, valid_student_id, valid_date


# ---------- input helpers ----------
def ask(prompt, allow_blank=False):
    """Ask for non-empty text."""
    while True:
        value = input(prompt).strip()
        if value or allow_blank:
            return value
        print("  Input cannot be empty.")


def ask_score(subject):
    """Ask for a score between 0 and 100 until valid."""
    while True:
        try:
            score = float(input(f"  {subject} score (0-100): "))
        except ValueError:
            print("  Please enter a number.")
            continue
        if 0 <= score <= 100:
            return score
        print("  Score must be between 0 and 100.")


def find_by_id(students, student_id):
    for s in students:
        if s.student_id.lower() == student_id.lower():
            return s
    return None


def pick_student(students):
    """Prompt for an ID and return the Student, or None."""
    student = find_by_id(students, ask("Student ID: "))
    if student is None:
        print("Student not found.")
    return student


# ---------- student management ----------
def add_student(students):
    while True:
        sid = ask("Student ID (e.g. STU001): ")
        if not valid_student_id(sid):
            print("  Invalid ID. Use 3-20 letters, digits, '-' or '/'.")
        elif find_by_id(students, sid):
            print("  That ID already exists.")
        else:
            break
    name = ask("Full name: ").title()
    class_name = ask("Class/Form (e.g. SS2): ")
    while (gender := ask("Gender (M/F): ").upper()) not in ("M", "F"):
        print("  Enter M or F.")
    while not valid_date(dob := ask("Date of birth (YYYY-MM-DD): ")):
        print("  Invalid date. Use YYYY-MM-DD.")
    students.append(Student(sid, name, class_name, gender, dob))
    storage.save_students(students)
    print(f"Student {name} added.")


def view_students(students):
    if not students:
        print("No students registered.")
        return
    print(f"{'ID':<12} {'Name':<25} {'Class':<8} {'Gender':<7} DOB")
    print("-" * 65)
    for s in students:
        print(s)


def search_students(students):
    term = ask("Search by ID or name: ").lower()
    matches = [s for s in students if term in s.student_id.lower() or term in s.name.lower()]
    if matches:
        for s in matches:
            print(s)
    else:
        print("No match found.")


def update_student(students):
    s = pick_student(students)
    if not s:
        return
    print("Leave blank to keep the current value.")
    s.name = ask(f"Name [{s.name}]: ", allow_blank=True).title() or s.name
    s.class_name = ask(f"Class [{s.class_name}]: ", allow_blank=True) or s.class_name
    gender = ask(f"Gender [{s.gender}]: ", allow_blank=True).upper()
    if gender in ("M", "F"):
        s.gender = gender
    dob = ask(f"DOB [{s.dob}]: ", allow_blank=True)
    if dob and valid_date(dob):
        s.dob = dob
    elif dob:
        print("  Invalid date ignored.")
    storage.save_students(students)
    print("Student updated.")


def delete_student(students):
    s = pick_student(students)
    if s and ask(f"Delete {s.name}? (y/n): ").lower() == "y":
        students.remove(s)
        storage.save_students(students)
        print("Student deleted.")


# ---------- scores ----------
def record_scores(students):
    s = pick_student(students)
    if not s:
        return
    print(f"Recording scores for {s.name} ({len(results.SUBJECTS)} subjects):")
    for subject in results.SUBJECTS:
        s.set_score(subject, ask_score(subject))
    storage.save_students(students)
    print("Scores saved.")


def update_score(students):
    s = pick_student(students)
    if not s:
        return
    if not s.scores:
        print("No scores recorded yet for this student.")
        return
    for i, subject in enumerate(s.scores, 1):
        print(f"  {i}. {subject}: {s.scores[subject]}")
    subjects = list(s.scores)
    try:
        choice = int(input("Pick subject number: "))
        subject = subjects[choice - 1]
    except (ValueError, IndexError):
        print("Invalid choice.")
        return
    s.set_score(subject, ask_score(subject))
    storage.save_students(students)
    print("Score updated.")


def show_report_card(students):
    s = pick_student(students)
    if s:
        if not s.scores:
            print("No scores recorded for this student yet.")
        else:
            print(reports.report_card(s))


# ---------- reports ----------
def list_results(students):
    if not students:
        print("No students registered.")
        return
    print("Sort by: 1) Average (high to low)  2) Name")
    choice = input("Choice: ").strip()
    ordered = results.sort_by_name(students) if choice == "2" else results.sort_by_average(students)
    print(reports.class_list(ordered))


def show_statistics(students):
    print(reports.class_statistics(students))


def export_report(students):
    if not students:
        print("Nothing to export.")
        return
    path = reports.save_report(reports.full_report(students))
    if path:
        print(f"Report saved to {path}")


MENU = """
===== STUDENT RESULT MANAGEMENT SYSTEM =====
 1. Add student              7. Display report card
 2. View all students        8. List results (sorted)
 3. Search student           9. Class statistics
 4. Update student          10. Export report to file
 5. Delete student           0. Exit
 6. Record / update scores
"""


def main():
    students = storage.load_students()
    actions = {
        "1": add_student, "2": view_students, "3": search_students,
        "4": update_student, "5": delete_student, "7": show_report_card,
        "8": list_results, "9": show_statistics, "10": export_report,
    }
    while True:
        print(MENU)
        choice = input("Choose an option: ").strip()
        if choice == "0":
            storage.save_students(students)
            print("Data saved. Goodbye!")
            break
        elif choice == "6":
            sub = input("  a) Record all scores  b) Update one score: ").strip().lower()
            (update_score if sub == "b" else record_scores)(students)
        elif choice in actions:
            actions[choice](students)
        else:
            print("Invalid option, try again.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram closed.")
