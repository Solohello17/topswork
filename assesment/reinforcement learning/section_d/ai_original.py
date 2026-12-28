# Food delivery RL episode

ACTIONS = {
    "accept_order": {"reward": 2, "location": "Restaurant"},
    "pick_up_food": {"reward": 3, "location": "Restaurant"},
    "drive_to_customer": {"reward": -1, "location": "Customer"},
    "deliver_order": {"reward": 10, "location": "Customer"},
    "wait": {"reward": -2, "location": None},
}


def take_action(state, action):
    reward = ACTIONS[action]["reward"]
    new_location = ACTIONS[action]["location"]

    if new_location is not None:
        state["location"] = new_location

    state["reward"] += reward
    state["step_count"] += 1
    return reward


def run_episode(actions):
    state = {"location": "Depot", "reward": 0, "step_count": 0}

    for action in actions:
        reward = take_action(state, action)
        print(f"Step {state['step_count']}: {action:<18} "
              f"reward = {reward:>3}  total = {state['reward']:>3}  "
              f"location = {state['location']}")

    print("\n--- Episode Summary ---")
    print("Total reward:", state["reward"])
    print("Total steps :", state["step_count"])
    print("Final location:", state["location"])


episode = [
    "accept_order",
    "pick_up_food",
    "wait",
    "drive_to_customer",
    "deliver_order",
]

run_episode(episode)
