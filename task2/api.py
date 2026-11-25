from fastapi import FastAPI, HTTPException
import pprint
from model import *


app = FastAPI()

@app.get("/")
def root():
    return { "message": "Salon API" }

@app.get('/categories')
def get_categories_endpoint():
    return [
        {
            "id": category.id,
            "name": category.name,
            "servicesCount": category.servicesCount
        } for category in categories
    ]

@app.get('/categories/{category_id}')
def get_category_endpoint(category_id: int):
    category = get_category(category_id)
    if category is None:
        raise HTTPException(404, detail="Category not found")

    return {
        "id": category.id,
        "name": category.name,
        "servicesCount": category.servicesCount
    }


print("Создание 2 записей")
first_appointment = create_appointment("Иванова А.А.", 1, 1, datetime.datetime(2026, 10, 20, 10, 0, 0))
second_appointment = create_appointment("Петрова А.А.", 1, 1, datetime.datetime(2026, 10, 20, 11, 0, 0))
print("Список записей:")
print(f"{"ФИО":<15} | {"Дата и время":<18}")
print(f"{"-" * 15}---{"-" * 18}")
for appointment in appointments:
    datetime_appointment_str = appointment.date_time.strftime("%d.%m.%Y %H:%M")
    print(f"{appointment.client_name:<15} | {datetime_appointment_str:<18}")

appointments.clear()

print()

print("Создание записи, где частично не заполнены поля")
no_correct_appointment = create_appointment("", 1, 1, datetime.datetime(2026, 10, 20, 12, 0, 0))
print("Количество записей:", len(appointments))

print()

create_category("Стрижки и укладки", [
    Service(3, "Окрашивание волос", 1500),
    Service(4, "Ламинирование волос", 2500),
    Service(5, "Кератиновое выпрямление и восстановление волос", 5000),
    Service(6, "Вечерняя укладка", 1500),
    Service(7, "Стрижка + массаж головы", 1500),
])
create_category("Маникюр и педикюр", [
    Service(8, "Японский эстетический маникюр P.Shine", 3200),
    Service(9, "Комбинированный маникюр с покрытием гель-лак Luxio", 3800),
    Service(10, "Аппаратный премиум педикюр KART", 5500),
    Service(11, "Экспресс маникюр и педикюр в 4 руки", 7800),
    Service(12, "Укрепление ногтей и IBX-терапия", 1800),
])
create_category("Брови и ресницы", [
    Service(13, "Коррекция бровей", 750),
    Service(14, "Окрашивание бровей", 1000),
    Service(15, "Окрашивание ресниц", 1000),
    Service(16, "Депиляция бровей", 750),
])
create_category("Спа-процедуры", [
    Service(17, "Обертывание листовыми водорослями", 3000),
    Service(18, "Медовый массаж", 2000),
    Service(19, "Спа-стоунтерапия", 3000),
    Service(20, "SPA-программа \"Морской бриз\"", 5000),
])

print("Задание 1. Список категорий")
print("HTTP Request:")
print("GET /categories")
print("HTTP Response:")
pprint.pprint(get_categories_endpoint())

print()

print("Задание 2. Информация по категории")
print("HTTP Request:")
print("GET /categories/1")
print("HTTP Response:")
print(get_category_endpoint(1))
print("HTTP Request:")
print("GET /categories/999")
print("HTTP Response:")
try:
    print(get_category_endpoint(999))
except HTTPException as e:
    print(e.status_code, e.detail)
