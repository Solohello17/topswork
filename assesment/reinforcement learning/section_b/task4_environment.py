# Section B - Task 4: Simple RL Environment Simulator


class DeliveryEnvironment:

    def __init__(self):
        self.current_state = {"location": "Restaurant", "pending_orders": 3}
        self.total_reward = 0
        self.step_count = 0

    def step(self, action):
        if action == "navigate_to_zone":
            self.current_state["location"] = "Customer Zone"
            reward = -1  # travelling costs time and fuel
        elif action == "deliver_order":
            at_zone = self.current_state["location"] == "Customer Zone"
            if at_zone and self.current_state["pending_orders"] > 0:
                self.current_state["pending_orders"] -= 1
                reward = 10
            else:
                reward = -5  # delivery is not possible here
        elif action == "wait":
            reward = -2
        else:
            raise ValueError("Unknown action: " + action)

        self.total_reward += reward
        self.step_count += 1

        print(f"Step {self.step_count}: {action}")
        print("  New state:", self.current_state)
        print("  Reward   :", reward)
        return reward


env = DeliveryEnvironment()

sequence = [
    "deliver_order",
    "navigate_to_zone",
    "deliver_order",
    "wait",
    "deliver_order",
    "deliver_order",
]

for action in sequence:
    env.step(action)

print("\nFinal total reward:", env.total_reward)
print("Total steps:", env.step_count)
