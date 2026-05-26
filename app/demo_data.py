from datetime import datetime, timezone

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import Expense, NotificationJob, Subscription, Team, User


def seed_demo_data(db: Session) -> None:
    if db.scalar(select(Team.id).limit(1)) is not None:
        return

    db.add_all(
        [
            Team(id=1, name="Acme"),
            Team(id=2, name="Globex"),
            User(
                id=1,
                team_id=1,
                email="owner@acme.test",
                role="owner",
                api_token="owner-token",
            ),
            User(
                id=2,
                team_id=1,
                email="manager@acme.test",
                role="manager",
                api_token="manager-token",
            ),
            User(
                id=3,
                team_id=1,
                email="employee@acme.test",
                role="employee",
                api_token="employee-token",
            ),
            User(
                id=4,
                team_id=2,
                email="manager@globex.test",
                role="manager",
                api_token="globex-manager-token",
            ),
            Expense(
                id=1,
                team_id=1,
                user_id=3,
                amount_cents=1000,
                description="Team lunch",
                status="pending",
            ),
            Expense(
                id=2,
                team_id=1,
                user_id=3,
                amount_cents=2500,
                description="Train ticket",
                status="approved",
                approved_by_user_id=2,
            ),
            Expense(
                id=3,
                team_id=2,
                user_id=4,
                amount_cents=9999,
                description="Other team retreat",
                status="pending",
            ),
            Subscription(
                id=1,
                team_id=1,
                plan="pro",
                seats=5,
                monthly_amount_cents=10000,
                status="active",
                current_period_start=datetime(2026, 1, 1, tzinfo=timezone.utc),
                current_period_end=datetime(2026, 1, 31, tzinfo=timezone.utc),
            ),
            Subscription(
                id=2,
                team_id=2,
                plan="pro",
                seats=3,
                monthly_amount_cents=6000,
                status="active",
                current_period_start=datetime(2026, 1, 1, tzinfo=timezone.utc),
                current_period_end=datetime(2026, 1, 31, tzinfo=timezone.utc),
            ),
            NotificationJob(
                id=1,
                team_id=1,
                user_id=3,
                kind="expense_approved",
                payload='{"expense_id": 1}',
                status="pending",
            ),
        ]
    )
    db.commit()
