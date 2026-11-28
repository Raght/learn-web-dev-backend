from fastapi import APIRouter, HTTPException
from sqlalchemy import select, func
from sqlalchemy.orm import Session

from database import engine
from models import Category, Service
from schemas import CategoryResponse, ServiceResponse


router = APIRouter(
  prefix="/categories",
  tags=["categories"]
)

@router.get('', response_model=list[CategoryResponse])
def get_categories():
  with Session(engine) as session:
    categories = session.scalars(select(Category)).all()

    result = []
    for category in categories:
      services_count = session.scalar(
        select(func.count(Service.id)).where(
          Service.category_id == category.id
        )
      )

      result.append({
        "id": category.id,
        "name": category.name,
        "servicesCount": services_count
      })

    return result

@router.get('/{category_id}')
def get_category(category_id: int):
  with Session(engine) as session:
    category = session.get(Category, category_id)

    if category is None:
      raise HTTPException(
        status_code=404,
        detail="Категория не найдена"
      )

    services_count = session.scalar(
      select(func.count(Service.id)).where(
        Service.category_id == category_id
      )
    )

    return {
      "id": category.id,
      "name": category.name,
      "servicesCount": services_count
    }

@router.get('/{category_id}/services', response_model=list[ServiceResponse])
def get_category_services(category_id: int):
  with Session(engine) as session:
    category = session.get(Category, category_id)

    if category is None:
      raise HTTPException(
        status_code=404,
        detail="Категория не найдена"
      )

    statement = select(Service).where(
      Service.category_id == category_id
    )
    services = session.scalars(statement).all()
    return services
