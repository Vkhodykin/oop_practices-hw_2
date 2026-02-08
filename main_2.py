# Задача №1
import math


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


# Задача №3
class ModelWindow:

    title: str
    up_left_corner_x: int
    up_left_corner_y: int
    width: int
    height: int
    color: str
    is_visible: bool
    is_framed: bool
    screen_width: int
    screen_height: int

    def __init__(self, title: str, up_left_corner_x: int, up_left_corner_y: int, width: int, height: int, color: str,
                 is_visible: bool, is_framed: bool) -> None:

        self.title = title
        self.x = up_left_corner_x
        self.y = up_left_corner_y
        self.width = width
        self.height = height
        self.color = color
        self.is_visible = is_visible
        self.is_framed = is_framed
        self.screen_width = 1960
        self.screen_height = 1080

        if width <= 0 or height <= 0:

            raise ValueError("Ширина и высота окна должны быть >= 1")

        if self.x < 0 or self.y < 0:

            raise ValueError("Координаты левого верхнего угла должны быть положительны")

        if self.x + self.width > self.screen_width or self.y + self.height > self.screen_height:

            raise ValueError("Окно не помещается в границы экрана")


    def fits_display(self, up_left_corner_x: int, up_left_corner_y: int, width: int, height: int) -> bool:

        if up_left_corner_x < 0 or up_left_corner_y < 0:

            return False

        if width < 1 or height < 1:

            return False

        if up_left_corner_x + width > self.screen_width or up_left_corner_y + height > self.screen_height:

            return False

        return True


    def move_horizontal(self, move_x: int) -> tuple[bool, str]:

        if not type(move_x) == int:

            return False, "Расстояние передвижения окна по горизонтали move_x должно быть целым числом"

        new_x = self.x + move_x

        if not self.fits_display(new_x, self.y, self.screen_width, self.screen_height):

            return False, f"Невозможно переместить, окно выходит за горизонтальные границы ({new_x} - {new_x + self.screen_width - 1})"

        self.x = new_x

        return True, f"Окно перемещено по горизонтали на {move_x} (новая координата левого угла x = {self.x})"


    def move_vertical(self, move_y: int) -> tuple[bool, str]:

        if not type(move_y) == int:

            return False, "Расстояние передвижения окна по вертикали move_y должно быть целым числом"

        new_y = self.y + move_y

        if not self.fits_display(self.x, new_y, self.screen_width, self.screen_height):

            return False, f"Невозможно переместить, окно выходит за вертикальные границы ({new_y} - {new_y + self.screen_height - 1})"

        self.y = new_y

        return True, f"Окно перемещено по вертикали на {move_y} (новая координата левого угла x = {self.y})"


    def resize(self, w_delta: int, h_delta) -> tuple[bool, str]:

        if not type(w_delta) == int:

            return False, f"Расстояние растяжения окна по горизонтали w_delta должно быть целым числом"

        if not type(h_delta) == int:

            return False, f"Расстояние растяжения окна по вертикали h_delta должно быть целым числом"

        new_width = self.screen_width + w_delta

        new_height = self.screen_height + h_delta

        if not self.fits_display(new_width, new_height, self.screen_width, self.screen_height):

            return False, f"Невозможно изменить размер, не помещается в границы экрана"

        self.screen_width = new_width

        self.screen_height = new_height

        return True, f"Размер окна изменен: ширина = {self.screen_width}, высота = {self.screen_height}"


    def set_color(self, color: str) -> tuple[bool, str]:

        if not type(color) == str:

            return False, "color должен быть строкой"

        self.color = color

        return True, f"Новый цвет окна: {self.color}"


    def set_visible(self, visible: bool) -> tuple[bool, str]:

        if not type(visible) == bool:

            return False, f"visible должно быть булевым значением"

        self.is_visible = visible

        state_result = "Окно видимо" if visible else "Окно невидимо"

        return True, f"Состояние видимости: {state_result}"


    def toggle_visibility(self) -> tuple[bool, str]:

        self.is_visible = not self.is_visible

        state_result = "Окно видимо" if self.is_visible else "Окно невидимо"

        return True, f"Видимость окна переключена: {state_result}"


    def set_framed(self, framed: bool) -> tuple[bool, str]:

        if not type(framed) == bool:

            return False, "framed должно быть булевым значением"

        self.is_framed = framed

        state_result = "Окно с рамкой" if self.is_framed else "Окно без рамки"

        return True, f"Видимость рамки переключена: {state_result}"


    def is_visible(self) -> bool:

        return self.is_visible


    def is_framed(self) -> bool:

        return self.is_framed


    def display(self) -> str:

        return (f"Заголовок: {self.title}\n"
                f"Позиция: x = {self.x}, y = {self.y}\n"
                f"Размер: ширина = {self.width}, высота = {self.height}\n"
                f"Цвет: {self.color}\n"
                f"Видимость окна: {"Окно видимо" if self.is_visible else "Окно невидимо"}\n"
                f"Видимость рамки: {"Окно с рамкой" if self.is_framed else "Окно без рамки"}\n"
                f"Размер экрана: {self.screen_width}x{self.screen_height}")


    def __str__(self) -> str:

        return self.display()


window = ModelWindow("Окно №1", 100, 80, 500, 300, "White", True, True)
window.move_horizontal(50)
window.resize(w_delta=50, h_delta=50)
window.display()

print(window)
print()


# Задача №4
class ArrayUtils:

    @staticmethod
    def sum_elements(arr: list[int]) -> int:
        return sum(arr)

    @staticmethod
    def prod_elements(arr: list[int]) -> int:
        prod = 1
        for element in arr:
            prod *= element

        return prod

    @staticmethod
    def reverse_elements(arr: list[int]) -> list[int]:
        return list(reversed(arr))

    @staticmethod
    def max_element(arr: list[int]) -> int:
        arr = list(arr)
        if not arr:
            raise ValueError("массив пуст")

        return max(arr)

    @staticmethod
    def min_element(arr: list[int]) -> int:
        arr = list(arr)
        if not arr:
            raise ValueError("массив пуст")

        return min(arr)

array = [2, 4, -7, 3, 6, -1, 9]

print(ArrayUtils.sum_elements(array))
print(ArrayUtils.prod_elements(array))
print(ArrayUtils.reverse_elements(array))
print(ArrayUtils.max_element(array))
print(ArrayUtils.min_element(array))

print()


# Задача №5
class Vector:

    x: float
    y: float
    z: float

    def __init__(self, x: float, y: float, z: float) -> None:
        self.x = x
        self.y = y
        self.z = z


    def __add__(self, other: "Vector") -> "Vector":

        if not type(other) is Vector:

            raise ValueError("Операнд должен быть Vector")

        return Vector(self.x + other.x, self.y + other.y, self.z + other.z)


    def __sub__(self, other: "Vector") -> "Vector":

        if not type(other) is Vector:

            raise ValueError("Операнд должен быть Vector")

        return Vector(self.x - other.x, self.y - other.y, self.z - other.z)


    def __mul__(self, other): # Не нашел как описать переменную other и результат двумя типами данных: Vector и float
        # Скалярное произведение
        if type(other) is Vector:

            return Vector(self.x * other.x, self.y * other.y, self.z * other.z)
        # Умножение на число
        elif type(other) is float or type(other) is int:

            return Vector(self.x * other, self.y * other, self.z * other)

        raise TypeError("Операнд должен быть Vector или число")


    def __rmul__(self, other) -> "Vector":
        # Умножение числа на вектор
        if type(other) is float or type(other) is int:

            return Vector(self.x * other, self.y * other, self.z * other)

        raise TypeError("Левый операнд должен быть число")


    def cross_prod(self, other: "Vector") -> "Vector":

        if not type(other) is Vector:

            raise TypeError("Операнд должен быть Vector")
        # Векторное произведение
        new_x = self.y * other.z - self.z * other.y
        new_y = self.z * other.x - self.x * other.z
        new_z = self.x * other.y - self.y * other.x

        return Vector(new_x, new_y, new_z)


    def norm(self) -> float:
        # Евклидова норма (длина) вектора
        return math.sqrt(self.x * self.x + self.y * self.y + self.z * self.z)


    def __str__(self) -> str:

        return f"({self.x}, {self.y}, {self.z})"


vector1 = Vector(1, 2, 3)
vector2 = Vector(4, 5, 6)

print(f"Вектор №1: {vector1}")
print(f"Вектор №2: {vector2}")

print(f"Вектор №1 + Вектор №2: {vector1 + vector2}")
print(f"Вектор №1 - Вектор №2: {vector1 - vector2}")
print(f"Вектор №2 - Вектор №1: {vector2 - vector1}")

print(f"Умножение Вектора №1 на число: {vector1 * 5}")
print(f"Умножение числа на Вектор №2: {-4 * vector2}")

print(f"Скалярное произведение Вектора №1 и Вектора №2: {vector1 * vector2}")
print(f"Векторное произведение Вектора №1 и Вектора №2: {vector1.cross_prod(vector2)}")
print(f"Векторное произведение Вектора №2 и Вектора №1: {vector2.cross_prod(vector1)}")

print(f"Норма (длина) Вектора №1: {vector1.norm()}")
print(f"Норма (длина) Вектора №2: {vector2.norm()}")

vector3 = vector1.cross_prod(vector2)
vector4 = vector2.cross_prod(vector1)
print(f"Норма (длина) Вектора №3, полученного в результате векторного произведения Вектора №1 и Вектора №2: {vector3.norm()}")
print(f"Норма (длина) Вектора №4, полученного в результате векторного произведения Вектора №2 и Вектора №1: {vector4.norm()}")

print()

