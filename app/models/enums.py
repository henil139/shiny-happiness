import enum

class TaskStatus(str, enum.Enum):
    to_do = "to_do"
    in_progress = "in_progress"
    under_review = "under_review"
    completed = "completed"

class TaskPriority(str, enum.Enum):
    low = "low"
    medium = "medium"
    high = "high"
