from typing import Callable, TypeVar

T = TypeVar("T", int, float, str)

def find_in_range(items: list[T], min_val: T, max_val: T) -> list[T]:
    return [item for item in items if min_val <= item <= max_val]


def parse_float(raw: str) -> float:
    return float(raw.replace(",", "."))


def parse_str(raw: str) -> str:
    if not raw.strip():
        raise ValueError
    return raw.strip()


def input_list(prompt: str, converter: Callable[[str], T]) -> list[T]:
    while True:
        raw_items = input(prompt).split()
        if not raw_items:
            print("Помилка: список не може бути порожнім.")
            continue
        try:
            return [converter(item) for item in raw_items]
        except ValueError:
            print("Помилка: один або кілька елементів мають неправильний тип. Спробуй ще раз.")


def input_range(converter: Callable[[str], T]) -> tuple[T, T]:
    while True:
        try:
            min_val = converter(input("Введи нижню межу діапазону: ").strip())
            max_val = converter(input("Введи верхню межу діапазону: ").strip())
            if min_val > max_val:
                print("Помилка: нижня межа не може бути більшою за верхню.")
                continue
            return min_val, max_val
        except ValueError:
            print("Помилка: введи коректні значення відповідного типу.")


print("--- Перевірка для цілих чисел (int) ---")
int_items = input_list("Введи цілі числа через пробіл: ", int)
int_min, int_max = input_range(int)
print("Результат:", find_in_range(int_items, int_min, int_max))

print("\n--- Перевірка для дробових чисел (float) ---")
float_items = input_list("Введи дробові числа через пробіл: ", parse_float)
float_min, float_max = input_range(parse_float)
print("Результат:", find_in_range(float_items, float_min, float_max))

print("\n--- Перевірка для рядків (str) ---")
str_items = input_list("Введи слова через пробіл: ", parse_str)
str_min, str_max = input_range(parse_str)
print("Результат:", find_in_range(str_items, str_min, str_max))