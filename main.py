from colorama import Fore, init

from src.find_min_max import find_min_max
from src.test_printing import test_printing_optimization

init(autoreset=True)

if __name__ == "__main__":
    numbers = [-3, 1, -4, 1, 5, -9, 2, 6, -5, 3, 5]
    minimum, maximum = find_min_max(numbers)
    print(f"{Fore.YELLOW}Завдання 1 — Мінімум: {minimum}, Максимум: {maximum}\n")

    test_printing_optimization()
