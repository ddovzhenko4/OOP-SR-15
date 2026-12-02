from typing import Generic, TypeVar

T = TypeVar("T", int, float)
U = TypeVar("U", int, float)


class NumberPair(Generic[T, U]):
    def __init__(self, first: T, second: U):
        self.first: T = first
        self.second: U = second

    def get_sum(self) -> float:
        return float(self.first + self.second)

    def __str__(self) -> str:
        return (
            f"Пара: ({self.first} [{type(self.first).__name__}], "
            f"{self.second} [{type(self.second).__name__}])"
        )


def input_number_by_choice(index: int) -> int | float:
    while True:
        type_choice = input(f"Обери тип {index}-го числа (1 — int, 2 — float): ").strip()
        if type_choice not in ("1", "2"):
            print("Помилка: введи 1 або 2.")
            continue

        while True:
            raw_val = input(f"Введи значення {index}-го числа: ").strip()
            try:
                if type_choice == "1":
                    return int(raw_val)
                return float(raw_val.replace(",", "."))
            except ValueError:
                expected = "ціле число" if type_choice == "1" else "дробове число"
                print(f"Помилка: очікується {expected}.")


first_num = input_number_by_choice(1)
second_num = input_number_by_choice(2)

pair = NumberPair(first_num, second_num)
print("\nСтворений об'єкт:", pair)
print("Сума елементів пари:", pair.get_sum())