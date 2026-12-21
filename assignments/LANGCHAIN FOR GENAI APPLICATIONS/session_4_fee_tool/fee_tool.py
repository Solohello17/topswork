"""Session 4, Task 3: fee calculation done in plain Python (no LLM arithmetic).

BrightPath Coaching Academy (fictional). Monthly fee_inr per course:
"""
from decimal import ROUND_HALF_UP, Decimal

from langchain_core.tools import tool

COURSES = {
    "Maths Foundation": {"fee_inr": 2000},
    "Science Booster": {"fee_inr": 2500},
    "English Speaking Basics": {"fee_inr": 1250},
}

SIBLING_DISCOUNT = 10  # percent, if siblings_enrolled >= 1
LONG_TERM_DISCOUNT = 5  # percent, if months >= 3 (discounts add up and apply once)


def _find_course(course):
    key = course.strip().lower()
    for name in COURSES:
        if key == name.lower() or key in name.lower():
            return name
    raise ValueError(f"Unknown course '{course}'. Courses: {', '.join(COURSES)}")


def calculate_fee(course, months, siblings_enrolled):
    """Total fee in whole rupees: monthly fee x months, minus combined discount applied once."""
    name = _find_course(course)
    if months < 1 or siblings_enrolled < 0:
        raise ValueError("months must be at least 1 and siblings_enrolled cannot be negative")
    discount = 0
    if siblings_enrolled >= 1:
        discount += SIBLING_DISCOUNT
    if months >= 3:
        discount += LONG_TERM_DISCOUNT
    total = Decimal(COURSES[name]["fee_inr"] * months) * (100 - discount) / 100
    return int(total.quantize(Decimal("1"), rounding=ROUND_HALF_UP))  # .5 rounds up, not to even


@tool
def fee_calculator(course: str, months: int, siblings_enrolled: int) -> str:
    """Calculate the exact total fee in Rs for a course. Use this for every fee question that
    involves a number of months or siblings. course is the course name, months is how many months,
    siblings_enrolled is how many siblings are already enrolled (0 if none)."""
    try:
        return f"Rs {calculate_fee(course, months, siblings_enrolled)}"
    except ValueError as e:
        return f"Error: {e}"


TOOLS = [fee_calculator]
