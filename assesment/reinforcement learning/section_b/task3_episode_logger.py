# Section B - Task 3: Action-Reward Episode Logger

actions = ["accept_order", "reject_order", "request_directions", "mark_delivered"]

rewards = {
    "accept_order": 2,
    "reject_order": -1,
    "request_directions": 0,
    "mark_delivered": 10,
}

episode = [
    "accept_order",
    "request_directions",
    "mark_delivered",
    "reject_order",
    "accept_order",
    "mark_delivered",
]

total_reward = 0

for step, action in enumerate(episode, start=1):
    reward = rewards[action]
    total_reward += reward
    print(f"Step {step}: {action:<20} reward = {reward:>3}   total = {total_reward}")

print("\nTotal episode reward:", total_reward)
