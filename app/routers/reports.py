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
def create_report(report: schemas.ReportCreate, db: Session = Depends(get_db)):
    new_report = models.Report(**report.dict())
    db.add(new_report)
    db.commit()
    db.refresh(new_report)
    return {"status": "success", "report_id": new_report.id}

# List all new reports (for workers/admin)
@router.get("/", response_model=list)
def get_reports(status: str = "new", db: Session = Depends(get_db)):
    reports = db.query(models.Report).filter(models.Report.status == status).all()
    return [{"id": rpt.id,
             "description": rpt.description,
             "lat": rpt.latitude,
             "lng": rpt.longitude,
             "photo_url": rpt.photo_url,
             "status": rpt.status,
             "claimed_by": rpt.claimed_by}
            for rpt in reports]

@router.patch("/{report_id}", response_model=dict)
def update_report(report_id: int, update: schemas.ReportUpdate, db: Session = Depends(get_db)):
    rpt = db.query(models.Report).get(report_id)
    for k,v in update.dict(exclude_unset=True).items():
        setattr(rpt, k, v)
    db.commit()
    return {"status": "updated"}