from fastapi import FastAPI
from app.database import Base, engine
from app.routers import auth, workers, public, reports, tips, admin

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Smart Waste Management API",
    description="API for Worker allocation, reporting, tips and more."
)

app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(workers.router, prefix="/workers", tags=["workers"])
app.include_router(public.router, prefix="/public", tags=["public"])
app.include_router(reports.router, prefix="/reports", tags=["reports"])
app.include_router(tips.router, prefix="/tips", tags=["tips"])
app.include_router(admin.router, prefix="/admin", tags=["admin"])