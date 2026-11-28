from fastapi import APIRouter, HTTPException
from sqlalchemy.orm import Session

from database import engine
from models import Appointment
from schemas import AppointmentCreate


router = APIRouter(
  prefix="/appointments",
  tags=["appointments"]
)

@router.post('', status_code=201)
def add_appointment(appointment: AppointmentCreate):
  with Session(autocommit=False, bind=engine) as session:
    db_data = session.query(Appointment).all()
    for booking in db_data:
      if appointment.time == booking.time:
        raise HTTPException(
          status_code=409,
          detail="Время уже занято"
        )

    db_appointment = Appointment(
      service_id=appointment.serviceId,
      day=appointment.date.day,
      month=appointment.date.month,
      year=appointment.date.year,
      time=appointment.time,
    )

    session.add(db_appointment)
    session.commit()
    session.refresh(db_appointment)

    return db_appointment
