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

