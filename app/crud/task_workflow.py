from app.models.enums import TaskStatus

ALLOWED_TRANSITIONS = {
    TaskStatus.to_do:{
        TaskStatus.in_progress
    },
    TaskStatus.in_progress:{
        TaskStatus.under_review
    },
    TaskStatus.under_review:{
        TaskStatus.completed
    },
    TaskStatus.completed:{set()}
}


