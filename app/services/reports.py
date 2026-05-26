from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models import Expense, User
from app.schemas import ExpenseReportRow, TeamReportRead
from app.services.cache import cache, make_cache_key


def team_report_cache_key(team_id: int) -> str:
    return make_cache_key("team-report", team_id=team_id)


def invalidate_team_report(team_id: int) -> None:
    cache.delete(team_report_cache_key(team_id))


def get_team_report(db: Session, current_user: User) -> TeamReportRead:
    cache_key = team_report_cache_key(current_user.team_id)
    cached_report = cache.get(cache_key)
    if cached_report is not None:
        return cached_report

    rows = db.execute(
        select(
            Expense.status,
            func.count(Expense.id),
            func.coalesce(func.sum(Expense.amount_cents), 0),
        )
        .where(Expense.team_id == current_user.team_id)
        .group_by(Expense.status)
        .order_by(Expense.status)
    ).all()

    expenses = [
        ExpenseReportRow(
            status=status,
            count=count,
            total_amount_cents=total_amount_cents,
        )
        for status, count, total_amount_cents in rows
    ]
    report = TeamReportRead(
        team_id=current_user.team_id,
        total_count=sum(row.count for row in expenses),
        total_amount_cents=sum(row.total_amount_cents for row in expenses),
        expenses=expenses,
    )
    cache.set(cache_key, report)
    return report
