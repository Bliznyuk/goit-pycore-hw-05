import re
from decimal import Decimal
from typing import Callable, Generator


def generator_numbers(text: str) -> Generator[Decimal]:
    """
    A generator that extracts decimal numbers from the given text.
    """

    for decimal in re.finditer(r"\s(\d+\.?\d+)\s", text):
        yield Decimal(decimal.group())


def sum_profit(text: str, func: Callable[[str], Generator[Decimal]]):
    total_sum = 0
    for decimal in func(text):
        total_sum += decimal
    return total_sum


text = "Загальний дохід працівника складається з декількох частин: 1000.01 як основний дохід, доповнений додатковими надходженнями 27.45 і 324.00 доларів."
total_income = sum_profit(text, generator_numbers)
print(f"Загальний дохід: {total_income}")
