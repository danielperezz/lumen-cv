from typing import Any

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from server.database import get_db
from server.models import ProfileDocument

router = APIRouter()

DEMO_OWNER_KEY = "demo"


@router.get("/profile")
def get_profile(db: Session = Depends(get_db)) -> dict[str, Any]:
    row = db.get(ProfileDocument, DEMO_OWNER_KEY)
    return row.document if row else {}


@router.put("/profile")
def put_profile(body: dict[str, Any], db: Session = Depends(get_db)) -> dict[str, Any]:
    row = db.get(ProfileDocument, DEMO_OWNER_KEY)
    if row is None:
        db.add(ProfileDocument(owner_key=DEMO_OWNER_KEY, document=body))
    else:
        row.document = body
    db.commit()
    return body
