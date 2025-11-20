from sqlalchemy import Column, Integer, String, Boolean, Float, ForeignKey, DateTime, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from backend.db import Base
import enum

class RoleEnum(str, enum.Enum):
    citizen = "citizen"
    worker = "worker"
    admin = "admin"

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String)
    email = Column(String, unique=True, index=True)
    password = Column(String)
    role = Column(Enum(RoleEnum), default=RoleEnum.citizen)
    perks = Column(Integer, default=0)

class Attendance(Base):
    __tablename__ = 'attendance'
    id = Column(Integer, primary_key=True)
    worker_id = Column(Integer, ForeignKey("users.id"))
    date = Column(String)
    present = Column(Boolean, default=False)
    worker = relationship("User", backref="attendance")

class Report(Base):
    __tablename__ = 'reports'
    id = Column(Integer, primary_key=True)
    citizen_id = Column(Integer, ForeignKey("users.id"))
    description = Column(String)
    photo = Column(String)
    latitude = Column(Float)
    longitude = Column(Float)
    status = Column(String, default="new")
    claimed_by = Column(Integer, ForeignKey("users.id"), nullable=True)
    cleaned_photo = Column(String, nullable=True)
    created_at = Column(DateTime, server_default=func.now())

class Tip(Base):
    __tablename__ = 'tips'
    id = Column(Integer, primary_key=True)
    title = Column(String)
    description = Column(String)
    category = Column(String)
    photo = Column(String, nullable=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    approved = Column(Boolean, default=False)
    likes = Column(Integer, default=0)
    created_at = Column(DateTime, server_default=func.now())