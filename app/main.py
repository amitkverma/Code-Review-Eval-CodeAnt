from fastapi import Depends, FastAPI

from app.auth import get_current_user
from app.models import User
from app.routes import billing, expenses, reports, uploads


def create_app() -> FastAPI:
    app = FastAPI(title="Code Review Benchmark API")

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok"}

    @app.get("/me")
    def me(current_user: User = Depends(get_current_user)) -> dict[str, int | str]:
        return {
            "id": current_user.id,
            "team_id": current_user.team_id,
            "email": current_user.email,
            "role": current_user.role,
        }

    app.include_router(expenses.router)
    app.include_router(billing.router)
    app.include_router(uploads.router)
    app.include_router(reports.router)

    return app


app = create_app()
