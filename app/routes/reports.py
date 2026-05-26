from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.auth import get_current_user
from app.database import get_db
from app.models import User
from app.schemas import TeamReportRead
from app.services.reports import get_team_report


router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("/team", response_model=TeamReportRead)
def team_report_route(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> TeamReportRead:
    return get_team_report(db, current_user)
