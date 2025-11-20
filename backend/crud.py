from sqlalchemy.orm import Session
import backend.models as models
import backend.schemas as schemas

def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate, hashed_pwd: str):
    db_user = models.User(name=user.name, email=user.email, password=hashed_pwd, role=user.role)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def mark_attendance(db: Session, attendance: schemas.AttendanceCreate):
    att = models.Attendance(**attendance.dict())
    db.add(att)
    db.commit()
    db.refresh(att)
    return att

def create_report(db: Session, report: schemas.ReportCreate):
    db_report = models.Report(**report.dict())
    db.add(db_report)
    db.commit()
    db.refresh(db_report)
    return db_report

def get_reports(db: Session, status="new"):
    return db.query(models.Report).filter(models.Report.status == status).all()

def claim_report(db: Session, report_id: int, worker_id: int):
    report = db.query(models.Report).get(report_id)
    report.status = "claimed"
    report.claimed_by = worker_id
    db.commit()
    db.refresh(report)
    return report

def update_report(db: Session, report_id: int, update: schemas.ReportUpdate):
    report = db.query(models.Report).get(report_id)
    for field, value in update.dict(exclude_unset=True).items():
        setattr(report, field, value)
    db.commit()
    db.refresh(report)
    return report

def create_tip(db: Session, tip: schemas.TipCreate):
    tip = models.Tip(**tip.dict())
    db.add(tip)
    db.commit()
    db.refresh(tip)
    return tip

def moderate_tip(db: Session, tip_id: int, approve: bool):
    tip = db.query(models.Tip).get(tip_id)
    tip.approved = approve
    db.commit()
    db.refresh(tip)
    return tip

def get_approved_tips(db: Session):
    return db.query(models.Tip).filter(models.Tip.approved == True).order_by(models.Tip.likes.desc()).all()