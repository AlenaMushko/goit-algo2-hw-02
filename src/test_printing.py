from colorama import Fore, Style, init

from src.optimize_printing import optimize_printing

init(autoreset=True)


def print_scenario(title: str, jobs: list[dict], constraints: dict) -> None:
    print(f"\n{Fore.CYAN}{Style.BRIGHT}{title}{Style.RESET_ALL}")

    result = optimize_printing(jobs, constraints)

    print(f"{Fore.YELLOW}Print order:{Style.RESET_ALL} {Fore.GREEN}{result['print_order']}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}Total time:{Style.RESET_ALL} {Fore.MAGENTA}{result['total_time']} minutes{Style.RESET_ALL}")


def test_printing_optimization() -> None:
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150},
    ]

    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150},
    ]

    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120},
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2,
    }

    print(f"{Fore.BLUE}{Style.BRIGHT}=== 3D Printing Optimization ==={Style.RESET_ALL}")

    print_scenario("Test 1 (same priority)", test1_jobs, constraints)
    print_scenario("Test 2 (different priorities)", test2_jobs, constraints)
    print_scenario("Test 3 (exceeding constraints)", test3_jobs, constraints)
