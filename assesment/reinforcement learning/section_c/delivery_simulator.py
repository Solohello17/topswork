# Section C - Food Delivery RL Concept Simulator

import random

ZONES = ["Satellite", "Navrangpura", "Bopal", "Maninagar"]
STEPS_PER_EPISODE = 6


def calculate_reward(is_on_time, customer_rating):
    """Reward for a finished delivery."""
    if is_on_time:
        return 10 + customer_rating
    return -5 + customer_rating


def choose_action(order):
    """The agent picks randomly from the actions possible right now."""
    if order is None:
        return random.choice(["accept_order", "wait"])
    if not order["arrived"]:
        return random.choice(["navigate", "wait"])
    return "deliver_order"


def take_step(state, order, action):
    """The environment applies the action and returns the order and reward."""
    if action == "accept_order":
        order = {"zone": random.choice(ZONES), "arrived": False, "waits": 0}
        reward = 2
    elif action == "navigate":
        state["location"] = order["zone"]
        order["arrived"] = True
        reward = -1
    elif action == "deliver_order":
        # An order delayed by waiting is late
        is_on_time = order["waits"] == 0
        reward = calculate_reward(is_on_time, random.randint(1, 5))
        state["orders_delivered"] += 1
        order = None
    else:
        if order is not None:
            order["waits"] += 1
        reward = -2

    state["total_reward"] += reward
    return order, reward


def run_episode(state):
    """Run one episode, print its summary and return its total reward."""
    state["location"] = "Restaurant"
    order = None
    history = []

    for step in range(1, STEPS_PER_EPISODE + 1):
        action = choose_action(order)
        order, reward = take_step(state, order, action)
        history.append((step, action, reward))
        print(f"Step {step}: {action:<15} reward {reward:>3} | "
              f"location {state['location']}, "
              f"delivered {state['orders_delivered']}, "
              f"total reward {state['total_reward']}")

    episode_reward = sum(item[2] for item in history)

    print("\n--- Episode Summary ---")
    for step, action, reward in history:
        print(f"{step}. {action:<15} {reward:>3}")
    print("Total episode reward:", episode_reward)
    return episode_reward


def show_stats(state, episode_rewards):
    print("\n--- Agent Stats ---")
    print("Current location :", state["location"])
    print("Orders delivered :", state["orders_delivered"])
    print("Episodes run     :", len(episode_rewards))
    print("Total reward     :", sum(episode_rewards))
    if episode_rewards:
        average = sum(episode_rewards) / len(episode_rewards)
        print("Average reward   :", round(average, 2))
    else:
        print("Average reward   : no episodes yet")


def main():
    state = {"location": "Restaurant", "orders_delivered": 0, "total_reward": 0}
    episode_rewards = []

    while True:
        print("\n===== Food Delivery RL Simulator =====")
        print("1. Start New Delivery Episode")
        print("2. View Agent Stats")
        print("3. Exit")

        try:
            choice = input("Enter your choice: ").strip()
        except (EOFError, KeyboardInterrupt):
            break

        if choice == "1":
            print(f"\nEpisode {len(episode_rewards) + 1}")
            episode_rewards.append(run_episode(state))
        elif choice == "2":
            show_stats(state, episode_rewards)
        elif choice == "3":
            break
        else:
            print("Invalid choice. Enter 1, 2 or 3.")

    print("Goodbye!")


if __name__ == "__main__":
    main()
