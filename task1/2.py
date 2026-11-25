import datetime

class Master:
    def __init__(self, master_id: int, name: str, specialization: str):
        self.master_id = master_id
        self.name = name
        self.specialization = specialization

class Service:
    def __init__(self, service_id: int, name: str, price: int):
        self.service_id = service_id
        self.name = name
        self.price = price


masters = [
    Master(1, "Анна", "Парикмахер"),
    Master(2, "Мария", "Массажист")
]

services = [
    Service(1, "Стрижка", 1500),
    Service(2, "Маникюр", 1200)
]


def get_master(master_id: int) -> Master | None:
    for master in masters:
        if master.master_id == master_id:
            return master
    return None

def get_service(service_id: int) -> Service | None:
    for service in services:
        if service.service_id == service_id:
            return service
    return None


class Appointment:
    def __init__(self, id: int, client_name: str, master: Master, service: Service, date_time: datetime.datetime):
        self.id = id
        self.client_name = client_name
        self.master = master
        self.service = service
        self.date_time = date_time


def check_datetime_within_business_hours(
    date_time: datetime.datetime,
    low_time: datetime.time,
    high_time: datetime.time
) -> bool:
    time = date_time.time()
    if low_time <= time <= high_time:
        return True
    return False


appointments = []
def create_appointment(client_name: str, master_id: int, service_id: int, date_time: datetime.datetime) -> dict | None:
    global appointments

    master = get_master(master_id)
    service = get_service(service_id)

    if not client_name \
       or master is None \
       or service is None \
       or date_time is None:
        return None

    if not check_datetime_within_business_hours(date_time, datetime.time(8, 0, 0), datetime.time(20, 0, 0)):
        return None

    appointment = Appointment(len(appointments) + 1, client_name, master, service, date_time)
    appointments.append(appointment)

    return appointment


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
