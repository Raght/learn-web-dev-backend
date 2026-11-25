from fastapi import FastAPI, HTTPException
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, Session
from sqlalchemy import String, Integer, ForeignKey, select, func


DATABASE_URL = "sqlite:///salon.db"


# ===== Model =====

class Base(DeclarativeBase):
    pass

class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[int] = mapped_column(String(100))

class Service(Base):
    __tablename__ = "services"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(String(500))
    duration: Mapped[int]
    price: Mapped[int]
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))
    image: Mapped[str | None] = mapped_column(String(200), nullable=True)

class Appointment(Base):
    __tablename__ = "appointments"

    id: Mapped[int] = mapped_column(primary_key=True)
    service_id: Mapped[int] = mapped_column(ForeignKey("services.id"))
    day: Mapped[int]
    month: Mapped[int]
    year: Mapped[int]
    time: Mapped[str] = mapped_column(String(5))

class Master(Base):
    __tablename__ = "masters"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    specialization: Mapped[str] = mapped_column(String(200))


# ===== API =====

app = FastAPI()
engine = create_engine(DATABASE_URL)
Base.metadata.create_all(engine)

# Root

@app.get("/")
def root():
    return {"message": "Salon API"}

# Master entity endpoints

@app.get("/masters")
def get_all_masters_endpoint():
    with Session(engine) as session:
        statement = select(Master)
        masters = session.scalars(statement).all()
        return masters

@app.get("/masters")
def get_masters_endpoint(specialization: str):
    with Session(engine) as session:
        statement = select(Master)
        if specialization:
            statement = statement.where(Master.specialization == specialization)
        masters = session.scalars(statement).all()
        return masters

@app.get("/masters/{master_id}")
def get_master_endpoint(master_id: int):
    with Session(engine) as session:
        master = session.get(Master, master_id)

        if master is None:
            raise HTTPException(
                status_code=404,
                detail="Мастер не найден"
            )

        return master

# Categories entity endpoints

@app.get("/categories")
def get_categories_endpoint():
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

@app.get("/categories/{category_id}")
def get_category_endpoint(category_id: int):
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
