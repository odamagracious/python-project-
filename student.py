"""Student class and input-validation helpers."""
import re
from datetime import datetime

ID_PATTERN = re.compile(r"^[A-Za-z0-9/\-]{3,20}$")
DATE_FORMAT = "%Y-%m-%d"


def valid_student_id(student_id):
    """Return True if the ID is 3-20 letters, digits, '/' or '-'."""
    return bool(ID_PATTERN.match(student_id))


def valid_date(text):
    """Return True if text is a real date in YYYY-MM-DD format."""
    try:
        datetime.strptime(text, DATE_FORMAT)
        return True
    except ValueError:
        return False


class Student:
    """Represents one student and their subject scores."""

    def __init__(self, student_id, name, class_name, gender, dob,
                 scores=None, date_entered=None):
        self.student_id = student_id
        self.name = name
        self.class_name = class_name
        self.gender = gender
        self.dob = dob
        self.scores = scores if scores is not None else {}   # {subject: score}
        self.date_entered = date_entered                     # when results were entered

    def set_score(self, subject, score):
        """Record or update a score and stamp the date/time."""
        self.scores[subject] = float(score)
        self.date_entered = datetime.now().strftime("%Y-%m-%d %H:%M")

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "class_name": self.class_name,
            "gender": self.gender,
            "dob": self.dob,
            "scores": self.scores,
            "date_entered": self.date_entered,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["student_id"], data["name"], data["class_name"],
            data["gender"], data["dob"],
            data.get("scores", {}), data.get("date_entered"),
        )

    def __str__(self):
        return f"{self.student_id:<12} {self.name:<25} {self.class_name:<8} {self.gender:<7} {self.dob}"
