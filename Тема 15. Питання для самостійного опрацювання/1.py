class Building:
    def __init__(self, address: str, floors: int):
        self.address = address
        self.floors = floors

    def display_info(self) -> str:
        return f"Будинок: {self.address}, поверхів: {self.floors}"


class AcademicBuilding(Building):
    def __init__(self, address: str, floors: int, faculty: str, classrooms: int):
        super().__init__(address, floors)
        self.faculty = faculty
        self.classrooms = classrooms

    def display_info(self) -> str:
        return (
            f"Навчальний корпус ({self.faculty}): {self.address}, "
            f"поверхів: {self.floors}, аудиторій: {self.classrooms}"
        )


def input_str(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Помилка: рядок не може бути порожнім. Спробуй ще раз.")


def input_int(prompt: str, min_val: int = 1, max_val: int = 1000) -> int:
    while True:
        try:
            value = int(input(prompt).strip())
            if min_val <= value <= max_val:
                return value
            print(f"Помилка: введи ціле число від {min_val} до {max_val}.")
        except ValueError:
            print("Помилка: потрібно ввести ціле число.")


buildings: list[Building] = []
count = input_int("Скільки об'єктів додати (1–10)? ", 1, 10)

for i in range(1, count + 1):
    print(f"\n--- Об'єкт №{i} ---")
    choice = input_int("Обери тип (1 — Будинок, 2 — Навчальний корпус): ", 1, 2)
    address = input_str("Введи адресу: ")
    floors = input_int("Введи кількість поверхів (1–200): ", 1, 200)

    if choice == 1:
        buildings.append(Building(address, floors))
    else:
        faculty = input_str("Введи назву факультету/відділення: ")
        classrooms = input_int("Введи кількість аудиторій (1–500): ", 1, 500)
        buildings.append(AcademicBuilding(address, floors, faculty, classrooms))

print("\n=== Список будівель ===")
for building in buildings:
    print(building.display_info())