from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from database import Base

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
