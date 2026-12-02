class DigitalDevice:
    def __init__(self, brand: str, model: str, battery_mah: int):
        self.brand = brand
        self.model = model
        self.battery_mah = battery_mah

    def display_info(self) -> str:
        return f"Цифровий пристрій: {self.brand} {self.model}, батарея: {self.battery_mah} мА·год"


class MobilePhone(DigitalDevice):
    def __init__(self, brand: str, model: str, battery_mah: int, os_name: str, sim_count: int):
        super().__init__(brand, model, battery_mah)
        self.os_name = os_name
        self.sim_count = sim_count

    def display_info(self) -> str:
        return (
            f"Мобільний телефон: {self.brand} {self.model} ({self.os_name}), "
            f"батарея: {self.battery_mah} мА·год, SIM-карт: {self.sim_count}"
        )


def input_str(prompt: str) -> str:
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Помилка: значення не може бути порожнім.")


def input_int(prompt: str, min_val: int = 1, max_val: int = 100000) -> int:
    while True:
        try:
            value = int(input(prompt).strip())
            if min_val <= value <= max_val:
                return value
            print(f"Помилка: число має бути в межах від {min_val} до {max_val}.")
        except ValueError:
            print("Помилка: введи коректне ціле число.")


devices: list[DigitalDevice] = []
count = input_int("Скільки пристроїв додати (1–10)? ", 1, 10)

for i in range(1, count + 1):
    print(f"\n--- Пристрій №{i} ---")
    choice = input_int("Обери тип (1 — Цифровий пристрій, 2 — Мобільний телефон): ", 1, 2)
    brand = input_str("Бренд: ")
    model = input_str("Модель: ")
    battery = input_int("Ємність батареї в мА·год (100–50000): ", 100, 50000)

    if choice == 1:
        devices.append(DigitalDevice(brand, model, battery))
    else:
        os_name = input_str("Операційна система: ")
        sim_count = input_int("Кількість SIM-карт (1–4): ", 1, 4)
        devices.append(MobilePhone(brand, model, battery, os_name, sim_count))

print("\n=== Каталог пристроїв ===")
for device in devices:
    print(device.display_info())