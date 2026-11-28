# Student Result Management System

A menu-driven Python application for managing student records and academic results.
Built for the *Introduction to Python Programming* project at New Horizon.

**Author:** Odama Gracious Echikebere

## Features
- Add, view, search, update and delete students (ID, name, class, gender, date of birth)
- Record scores for 5 subjects, update scores, view report cards
- Total, average and grade (A–F) calculated automatically
- Sort by average or name, class statistics (highest, lowest, class average)
- Export a text report to the `reports/` folder
- Data saved automatically to `data/students.json` and loaded on start-up

## How to run
Requires Python 3.8+ (no external packages).

```
git clone https://github.com/<your-username>/student-result-system.git
cd student-result-system
python main.py
```

## Project structure
```
main.py       menu and user interaction
student.py    Student class + validation (regex, dates)
results.py    totals, averages, grading, sorting
storage.py    JSON load/save with error handling
reports.py    report card, class list, statistics, file export
data/         students.json (created automatically)
reports/      exported text reports
```

## Grading scale
| Average | Grade |
|---------|-------|
| 70–100  | A |
| 60–69   | B |
| 50–59   | C |
| 40–49   | D |
| 0–39    | F |

## Python concepts used
Variables and type conversion, if/elif/else, for/while loops, lists, tuples and
dictionaries, functions with return values, sorting (`sorted` with `key`),
exception handling (`try/except/else`), JSON file handling, multiple modules,
OOP (`Student` class), `datetime`, `os`, `json`, and `re` (regular expressions).
