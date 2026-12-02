from typing import Generic, TypeVar

T = TypeVar("T", int, float)
U = TypeVar("U", int, float)


class Vehicle:
    def __init__(self, brand: str, model: str, year: int, price_usd: float):
        self.brand = brand
        self.model = model
        self.year = year
        self.price_usd = price_usd

    def to_card(self) -> str:
        return f"{self.brand} {self.model} ({self.year}) — ${self.price_usd:,.2f}"


class PassengerCar(Vehicle):
    def __init__(self, brand: str, model: str, year: int, price_usd: float, engine_volume: float):
        super().__init__(brand, model, year, price_usd)
        self.engine_volume = engine_volume

    def to_card(self) -> str:
        return f"{super().to_card()} | Двигун: {self.engine_volume} л"


class ElectricCar(Vehicle):
    def __init__(self, brand: str, model: str, year: int, price_usd: float, range_km: int):
        super().__init__(brand, model, year, price_usd)
        self.range_km = range_km

    def to_card(self) -> str:
        return f"{super().to_card()} | Запас ходу: {self.range_km} км"


def filter_in_range(values: list[T], min_val: T, max_val: T) -> list[T]:
    return [v for v in values if min_val <= v <= max_val]


class CarSpecPair(Generic[T, U]):
    def __init__(self, primary: T, secondary: U):
        self.primary = primary
        self.secondary = secondary

    def format_spec(self, label1: str, label2: str) -> str:
        return f"{label1}: {self.primary} | {label2}: {self.secondary}"


def input_str(prompt: str) -> str:
    while True:
        val = input(prompt).strip()
        if val:
            return val
        print("Помилка: поле не може бути порожнім.")


def input_int(prompt: str, min_val: int, max_val: int) -> int:
    while True:
        try:
            val = int(input(prompt).strip())
            if min_val <= val <= max_val:
                return val
            print(f"Помилка: введи ціле число від {min_val} до {max_val}.")
        except ValueError:
            print("Помилка: потрібно ввести ціле число.")


def input_float(prompt: str, min_val: float, max_val: float) -> float:
    while True:
        try:
            val = float(input(prompt).strip().replace(",", "."))
            if min_val <= val <= max_val:
                return val
            print(f"Помилка: введи число від {min_val} до {max_val}.")
        except ValueError:
            print("Помилка: потрібно ввести число.")


catalog: list[Vehicle] = []
n = input_int("Скільки оголошень додати в базу AutoMatch (1–10)? ", 1, 10)

for i in range(1, n + 1):
    print(f"\n--- Оголошення №{i} ---")
    car_type = input_int("Тип авто (1 — ДВЗ, 2 — Електромобіль): ", 1, 2)
    brand = input_str("Марка: ")
    model = input_str("Модель: ")
    year = input_int("Рік випуску (1950–2026): ", 1950, 2026)
    price = input_float("Ціна в USD (500–500000): ", 500.0, 500000.0)

    if car_type == 1:
        volume = input_float("Об'єм двигуна в літрах (0.6–8.0): ", 0.6, 8.0)
        catalog.append(PassengerCar(brand, model, year, price, volume))
    else:
        range_km = input_int("Запас ходу в км (50–1500): ", 50, 1500)
        catalog.append(ElectricCar(brand, model, year, price, range_km))

print("\n=== Усі оголошення AutoMatch ===")
for car in catalog:
    print(" -", car.to_card())

print("\n--- Пошук за бюджетом ---")
while True:
    min_budget = input_float("Мінімальна ціна ($): ", 0.0, 500000.0)
    max_budget = input_float("Максимальна ціна ($): ", 0.0, 500000.0)
    if min_budget <= max_budget:
        break
    print("Помилка: мінімальна ціна не може перевищувати максимальну.")

matched_prices = filter_in_range([car.price_usd for car in catalog], min_budget, max_budget)
print("Знайдені ціни в діапазоні:", matched_prices)

first_car = catalog[0]
summary = CarSpecPair[int, float](first_car.year, first_car.price_usd)
print("Ринкова пара першого авто:", summary.format_spec("Рік", "Ціна ($)"))