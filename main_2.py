# Задача №1
class Patient:

    surname: str
    first_name: str
    last_name: str
    patronymic: str
    age: int
    disease: str
    date: str
    time: str

    def __init__(self, surname: str, first_name: str, patronymic: str, age: float, disease: str) -> None:

        self.surname = surname
        self.first_name = first_name
        self.patronymic = patronymic
        self.age = age
        self.disease = disease

    def make_appointment(self, date: str, time: str) -> str:

        return f"Уведомление: пациент {self.surname} {self.first_name} {self.patronymic}, записан на {date}, в {time} ч."


    def display_info(self) -> str:

        return (
                f"Информация о пациенте:\n"
                f"ФИО: {self.surname} {self.first_name} {self.patronymic}\n"
                f"Возраст: {self.age}\n"
                f"Текущее заболевание: {self.disease}"
        )


patient_1 = Patient("Иванов", "Иван", "Иванович", 45, "ОРВИ")

print(patient_1.display_info())

print(patient_1.make_appointment("12.02.2026", "12:00"))
print()

# Задача №2
class TouristSpot:

    name_place: str
    location_country: str
    landmarks_type: str
    tourist_name: str

    def __init__(self, name_place: str, location_country: str, landmarks_type: str, tourist_name: str) -> None:

        self.name_place = name_place
        self.location_country = location_country
        self.landmarks_type = landmarks_type
        self.tourist_name = tourist_name

    def visit_place(self) -> str:

        return (f"Уведомление: турист {self.tourist_name} посетил достопримечательность {self.name_place} "
                f"в стране {self.location_country}")

    def display_info(self) -> str:

        return (f"Информация о туристическом месте:\n"
                f"Название места: {self.name_place}\n"
                f"Страна расположения: {self.location_country}\n"
                f"Тип достопримечательности: {self.landmarks_type}")

spot_1 = TouristSpot("Водопад Виктория", "Южная Африка", "природная", "Федор")

print(spot_1.visit_place())

print(spot_1.display_info())
print()

