from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app import models, schemas, database

router = APIRouter()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=dict)
def add_tip(tip: schemas.TipCreate, db: Session = Depends(get_db)):
    new_tip = models.Tip(**tip.dict(), approved=False)
    db.add(new_tip)
    db.commit()
    db.refresh(new_tip)
    return {"status": "submitted", "tip_id": new_tip.id}

@router.get("/", response_model=list)
def get_approved_tips(db: Session = Depends(get_db)):
    tips = db.query(models.Tip).filter(models.Tip.approved == True).order_by(models.Tip.likes.desc()).all()
    return [{"id": t.id, "title": t.title, "description": t.description, "category": t.category, "likes": t.likes} for t in tips]

@router.patch("/{tip_id}/moderate", response_model=dict)
def moderate_tip(tip_id: int, mod: schemas.TipModerate, db: Session = Depends(get_db)):
    tip = db.query(models.Tip).get(tip_id)
    tip.approved = mod.approved
    db.commit()
    return {"status": "set", "approved": tip.approved}