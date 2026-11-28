from pydantic import BaseModel, Field

class AppointmentDate(BaseModel):
  day: int = Field(ge=1, le=31)
  month: int = Field(ge=0, le=11)
  year: int

class AppointmentCreate(BaseModel):
  serviceId: int = Field(gt=0)
  date: AppointmentDate
  time: str
  name: str = Field(min_length=2, max_length=100)
  phone: str = Field(min_length=5, max_length=30)
  comment: str = Field(default="", max_length=500)

class CategoryResponse(BaseModel):
  id: int
  name: str
  servicesCount: int

class ServiceResponse(BaseModel):
  id: int
  title: str
  description: str | None
  duration: int
  price: int

class ServiceCreate(BaseModel):
  categoryId: int
  title: str = Field(min_length=1, max_length=100)
  desc: str
  duration: int = Field(ge=30, le=180)
  price: int = Field(gt=0)
