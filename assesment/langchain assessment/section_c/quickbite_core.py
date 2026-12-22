"""Menu search, delivery tool, few-shot prompt and agent for QuickBite AI."""
import json
import os
import re
import sys
from pathlib import Path

import requests
from langchain.agents import create_agent
from langchain_core.tools import tool

sys.path.append(str(Path(__file__).resolve().parents[1]))
from llm_config import get_agent_llm  # noqa: E402

API_URL = os.getenv("DELIVERY_API_URL", "http://127.0.0.1:5000/predict")
MENU = json.loads(Path(__file__).with_name("menu.json").read_text(encoding="utf-8"))


def search_menu(message, diet, top_k=3):
    """Filter by diet and any cuisine mentioned, then rank by keyword match."""
    text = message.lower()
    items = [m for m in MENU if m["veg"] or diet != "Vegetarian"]

    cuisines = {m["cuisine"] for m in MENU if m["cuisine"].lower() in text}
    if cuisines:
        items = [m for m in items if m["cuisine"] in cuisines]

    words = set(re.findall(r"[a-z]{4,}", text))

    def score(item):
        return len(words & set(item["name"].lower().split()))

    return sorted(items, key=lambda m: (-score(m), m["price"]))[:top_k]


@tool
def get_delivery_estimate(distance_km: float, num_items: int, rain_flag: int) -> str:
    """Estimate delivery time for an order.

    Args:
        distance_km: distance from restaurant to customer in kilometres.
        num_items: number of items in the order.
        rain_flag: 1 if it is raining, otherwise 0.
    """
    payload = {"distance_km": distance_km, "num_items": num_items,
               "rain_flag": rain_flag}
    try:
        response = requests.post(API_URL, json=payload, timeout=10)
        response.raise_for_status()
        minutes = response.json()["predicted_delivery_time_min"]
    except requests.RequestException as exc:
        return f"The delivery estimate service is unavailable ({exc})."
    weather = "rainy" if rain_flag else "clear"
    return (f"Estimated delivery time is about {minutes} minutes for "
            f"{num_items} item(s) over {distance_km} km in {weather} weather.")


FEW_SHOT = """Example 1
User: Suggest something spicy for lunch.
QuickBite: Try the Chilli Chicken (Rs 270, Chinese). Hot, saucy and quick to enjoy. Shall I add it?

Example 2
User: How long will 3 items take? I am 7 km away and it is raining.
(QuickBite calls get_delivery_estimate with distance_km=7, num_items=3, rain_flag=1)
QuickBite: About 44 minutes. Rain slows our riders a little, so hang tight!"""


def system_prompt(address, diet, matches):
    menu_lines = "\n".join(
        f"- {m['name']} ({m['cuisine']}, Rs {m['price']}, "
        f"{'veg' if m['veg'] else 'non-veg'})" for m in matches
    ) or "- no matching items"
    return f"""You are QuickBite, a food delivery assistant.
Customer address: {address or 'not given yet'}
Dietary preference: {diet}
Always respect the dietary preference and do not ask for the address again.

Menu matches for this message (recommend only from these):
{menu_lines}

For any question about how long an order will take, call get_delivery_estimate
and report the number it returns. Never take a time from the examples.
If distance, item count or weather is unknown, ask for it instead of guessing.

Reply in the same tone, length and format as these examples. The example values
are not facts about this customer.
{FEW_SHOT}"""


def ask(message, address, diet, memory, llm=None):
    """One turn: build the context, run the agent, save the turn to memory."""
    matches = search_menu(message, diet)
    agent = create_agent(llm or get_agent_llm(), [get_delivery_estimate],
                         system_prompt=system_prompt(address, diet, matches))
    history = memory.load_memory_variables({})["history"]
    result = agent.invoke({"messages": history + [("user", message)]})
    reply = result["messages"][-1].text  # Gemini may return content blocks
    memory.save_context({"input": message}, {"output": reply})
    return reply
