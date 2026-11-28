from fastapi import APIRouter, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from database import engine
from models import Service, Appointment
from schemas import ServiceCreate, ServiceResponse


router = APIRouter(
  prefix="/services",
  tags=["services"]
)

@router.get("", response_model=list[ServiceResponse])
def get_services():
  with Session(engine) as session:
    services = session.scalars(select(Service)).all()
    return services

@router.post("", status_code=201)
def add_service(service: ServiceCreate):
  with Session(autocommit=False, bind=engine) as session:
    db_service = Service(
      category_id=service.categoryId,
      title=service.title,
      description=service.descr,
      duration=service.duration,
      price=service.price,
    )

    session.add(db_service)
    session.commit()
    session.refresh(db_service)

    return db_service

@router.get("/services/{service_id}/slots")
def get_service_slots_endpoint(
  service_id: int,
  day: int | None = None,
  month: int | None = None,
  year: int | None = None
):
  if day is None or month is None or year is None:
    raise HTTPException(
      status_code=400,
      detail="Требуются параметры day, month, year"
    )
  with Session(engine) as session:
    service = session.get(Service, service_id)
    work_start = 10*60
    work_end = 18*60
    step = 30
    slot_starts = range(
      work_start, 
      work_end - service.duration + 1, 
      step
    )

    statement = (
      select(Appointment, Service)
      .join(
        Service, Appointment.service_id == Service.id
      )
      .where(
        Appointment.day == day,
        Appointment.month == month,
        Appointment.year == year
      )
    )
    appointments = session.execute(statement).all()
    slots = []
    for slot_start in slot_starts:
      slot_end = slot_start + service.duration
      available = True
      for booking, booked_service in appointments:
        booking_start = time_to_minutes(booking.time)
        booking_end = booking_start + booked_service.duration
        overlaps = slot_start < booking_end and slot_end > booking_start
        if overlaps:
          available = False

        slots.append({
          "time": minutes_to_time(slot_start),
          "available": available
        })
    return{
      "date": {
        "day": day,
        "month": month,
        "year": year
      },
      "slots": slots
    }


def time_to_minutes(value: str) -> int:
  hours, minutes = map(int, value.split(':'))
  return hours * 60 + minutes

def minutes_to_time(value: int) -> str:
  hours = value // 60
  minutes = value % 60
  return f"{hours:02d}:{minutes:02d}"
