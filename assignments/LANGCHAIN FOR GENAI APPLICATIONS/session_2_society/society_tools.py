"""Session 2, Task 3: two LangChain tools for the fictional "Green Meadows Residency" housing society."""
from langchain_core.tools import tool

SOCIETY_RULES = {
    "parking": "Each flat gets one reserved parking slot. A second vehicle needs written approval from the committee and costs Rs 500 per month.",
    "visitor parking": "Visitor vehicles may park in the guest bay for up to 4 hours. Overnight guest parking needs a gate pass.",
    "water": "Water supply runs 6-9 AM and 6-8 PM. Tank cleaning is done on the first Sunday of every month.",
    "visitors": "All visitors must be registered at the gate. Visitors are allowed between 8 AM and 10 PM; later entry needs the resident's call to security.",
    "noise": "Quiet hours are 10 PM to 6 AM. Loud music or construction work is not allowed during quiet hours.",
    "pets": "Pets must be vaccinated and kept on a leash in common areas. Owners must clean up after their pets.",
    "garbage": "Segregate wet and dry waste. Collection happens daily between 7 and 9 AM at the ground-floor bins.",
    "maintenance": "Maintenance dues must be paid by the 10th of every month. A late fee of Rs 100 applies after that date.",
}


@tool
def calculator(a: float, b: float, operation: str) -> float:
    """Add or multiply two numbers for maintenance-dues sums. operation must be 'add' or 'multiply'."""
    op = operation.strip().lower()
    if op == "add":
        return a + b
    if op == "multiply":
        return a * b
    raise ValueError("operation must be 'add' or 'multiply'")


@tool
def rule_lookup(keyword: str) -> str:
    """Look up a Green Meadows society rule (parking, water, visitors, noise, pets, garbage, maintenance) by keyword."""
    kw = keyword.strip().lower()
    matches = [
        f"{topic}: {text}"
        for topic, text in SOCIETY_RULES.items()
        if kw in topic or topic in kw or kw in text.lower()
    ]
    return "\n".join(matches) if matches else f"No rule found for '{keyword}'."


TOOLS = [calculator, rule_lookup]


if __name__ == "__main__":
    # Test each tool directly with 3 inputs and save the results
    calc_inputs = [
        {"a": 40, "b": 1500, "operation": "multiply"},
        {"a": 60000, "b": 12500, "operation": "add"},
        {"a": 25, "b": 1800, "operation": "multiply"},
    ]
    rule_inputs = ["parking", "water", "pets"]

    lines = ["CALCULATOR TOOL"]
    for inp in calc_inputs:
        lines.append(f"input: {inp}\nresult: {calculator.invoke(inp)}\n")
    lines.append("RULE_LOOKUP TOOL")
    for kw in rule_inputs:
        lines.append(f"input: {kw!r}\nresult: {rule_lookup.invoke({'keyword': kw})}\n")

    text = "\n".join(lines)
    with open("tool_tests.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(text)
