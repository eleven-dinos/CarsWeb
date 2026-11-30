from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from app.auth import require_staff
from app.database import get_db
from app.models import AuditLog
from app.templates_setup import templates

router = APIRouter()


@router.get("/audit")
def list_audit(request: Request, db: Session = Depends(get_db), current_user=Depends(require_staff)):
    entries = db.query(AuditLog).order_by(AuditLog.id.desc()).limit(200).all()
    context = {"entries": entries}
    return templates.TemplateResponse(request, "audit/list.html", context)
