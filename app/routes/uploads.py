from fastapi import APIRouter, Depends, File, Form, UploadFile
from sqlalchemy.orm import Session

from app.auth import get_current_user
from app.database import get_db
from app.models import User
from app.schemas import ReceiptRead
from app.services.uploads import create_receipt_metadata


router = APIRouter(prefix="/uploads", tags=["uploads"])


@router.post("/receipts", response_model=ReceiptRead, status_code=201)
def upload_receipt_route(
    expense_id: int = Form(),
    file: UploadFile = File(),
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    return create_receipt_metadata(db, expense_id, file, current_user)
