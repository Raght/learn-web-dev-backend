from fastapi import FastAPI, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select, func

from database import engine, Base
from models import Service, Category, Master, Appointment
from routers import categories, services, appointments


app = FastAPI()
app.include_router(categories.router)
app.include_router(services.router)
app.include_router(appointments.router)
Base.metadata.create_all(engine)


@app.get("/")
def root():
  return {"message": "Salon API"}


@app.get('/masters')
def get_masters_endpoint(specialization: str | None = None):
  with Session(engine) as session:
    statement = select(Master)
    if specialization:
      statement = statement.where(Master.specialization == specialization)
    masters = session.scalars(statement).all()
    return masters

@app.get('/masters/{master_id}')
def get_master_endpoint(master_id: int):
  with Session(engine) as session:
    master = session.get(Master, master_id)

    if master is None:
      raise HTTPException(
        status_code=404,
        detail="Мастер не найден"
      )

    return master
