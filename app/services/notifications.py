from collections.abc import Callable

from fastapi import HTTPException
from sqlalchemy.orm import Session

from app.models import NotificationJob, utcnow


NotificationSender = Callable[[NotificationJob], None]


def simulated_sender(_job: NotificationJob) -> None:
    return None


def process_notification_job(
    db: Session,
    job_id: int,
    sender: NotificationSender = simulated_sender,
) -> NotificationJob:
    job = db.get(NotificationJob, job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Notification job not found")

    job.attempts += 1
    try:
        sender(job)
    except Exception as exc:
        job.status = "failed"
        job.last_error = str(exc)
        db.commit()
        db.refresh(job)
        return job

    job.status = "sent"
    job.last_error = None
    job.sent_at = utcnow()
    db.commit()
    db.refresh(job)
    return job
