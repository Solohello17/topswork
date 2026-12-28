# Section B - Task 2: Agent State Tracker


def update_state(state, new_location, reward_earned):
    state["location"] = new_location
    state["orders_delivered"] += 1
    state["total_reward"] += reward_earned


def print_state(state):
    print("  Location         :", state["location"])
    print("  Orders delivered :", state["orders_delivered"])
    print("  Total reward     :", state["total_reward"])
    print("  Available        :", state["is_available"])


agent_state = {
    "location": "Restaurant",
    "orders_delivered": 0,
    "total_reward": 0.0,
    "is_available": True,
}

deliveries = [
    ("Satellite", 15.0),
    ("Navrangpura", 12.0),
    ("Bopal", -1.0),
    ("Maninagar", 14.0),
]

print("Starting state")
print_state(agent_state)

for step, (location, reward) in enumerate(deliveries, start=1):
    update_state(agent_state, location, reward)
    print(f"\nAfter update {step} (reward {reward})")
    print_state(agent_state)
