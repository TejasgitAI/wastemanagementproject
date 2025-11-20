from pydantic import BaseModel, EmailStr
from typing import Optional

class UserRegister(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: Optional[str] = "citizen"

class UserOut(BaseModel):
    id: int
    name: str
    role: str
    class Config:
        orm_mode = True

class AttendanceCreate(BaseModel):
    worker_id: int
    date: str
    present: bool

class ReportCreate(BaseModel):
    citizen_id: int
    description: str
    latitude: float
    longitude: float
    photo_url: Optional[str] = None

class ReportUpdate(BaseModel):
    status: Optional[str] = None
    claimed_by: Optional[int] = None
    cleaned_photo_url: Optional[str] = None

class TipCreate(BaseModel):
    title: str
    description: str
    category: str
    photo_url: Optional[str]
    user_id: Optional[int]

class TipModerate(BaseModel):
    approved: bool