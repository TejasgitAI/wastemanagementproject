from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime

class UserBase(BaseModel):
    name: str
    email: EmailStr

class UserCreate(UserBase):
    password: str
    role: str = "citizen"

class UserOut(UserBase):
    id: int
    role: str
    perks: int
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
    photo: Optional[str]

class ReportOut(BaseModel):
    id: int
    description: str
    latitude: float
    longitude: float
    status: str
    claimed_by: Optional[int]
    cleaned_photo: Optional[str]
    created_at: datetime
    class Config:
        orm_mode = True

class ReportClaim(BaseModel):
    worker_id: int

class ReportUpdate(BaseModel):
    status: Optional[str]
    claimed_by: Optional[int]
    cleaned_photo: Optional[str]

class TipCreate(BaseModel):
    title: str
    description: str
    category: str
    photo: Optional[str]
    user_id: Optional[int]

class TipModerate(BaseModel):
    approved: bool

class TipOut(BaseModel):
    id: int
    title: str
    description: str
    category: str
    photo: Optional[str]
    likes: int
    approved: bool
    created_at: datetime
    class Config:
        orm_mode = True