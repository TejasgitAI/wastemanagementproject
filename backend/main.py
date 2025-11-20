from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from backend.db import SessionLocal, engine, Base
import backend.models as models
import backend.schemas as schemas
import backend.crud as crud
from backend.utils import hash_password, verify_password

from fastapi.middleware.cors import CORSMiddleware

models.Base.metadata.create_all(bind=engine)

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- USER AUTH ---
@app.post("/register", response_model=schemas.UserOut)
def register_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_email(db, user.email)
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    hashed_pwd = hash_password(user.password)
    user = crud.create_user(db, user, hashed_pwd)
    return user

@app.post("/login")
def login(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_email(db, user.email)
    if not db_user or not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return {"user_id": db_user.id, "role": db_user.role, "perks": db_user.perks}

# --- ATTENDANCE ---
@app.post("/attendance")
def mark_attendance(att: schemas.AttendanceCreate, db: Session = Depends(get_db)):
    return crud.mark_attendance(db, att)

# --- REPORTS ---
@app.post("/report", response_model=schemas.ReportOut)
def create_report(report: schemas.ReportCreate, db: Session = Depends(get_db)):
    return crud.create_report(db, report)

@app.get("/reports", response_model=list[schemas.ReportOut])
def list_reports(status:str="new", db:Session=Depends(get_db)):
    return crud.get_reports(db, status)

@app.patch("/report/{report_id}/claim")
def claim_report(report_id: int, rc: schemas.ReportClaim, db: Session = Depends(get_db)):
    return crud.claim_report(db, report_id, rc.worker_id)

@app.patch("/report/{report_id}")
def update_report(report_id: int, update: schemas.ReportUpdate, db: Session = Depends(get_db)):
    return crud.update_report(db, report_id, update)

# --- TIPS ---
@app.post("/tip", response_model=schemas.TipOut)
def add_tip(tip: schemas.TipCreate, db: Session = Depends(get_db)):
    return crud.create_tip(db, tip)

@app.get("/tips", response_model=list[schemas.TipOut])
def all_tips(db: Session = Depends(get_db)):
    return crud.get_approved_tips(db)

@app.patch("/tip/{tip_id}/moderate")
def moderate_tip(tip_id:int, action:schemas.TipModerate, db: Session = Depends(get_db)):
    return crud.moderate_tip(db, tip_id, action.approved)