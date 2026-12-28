# Section B - Task 1: Delivery Reward Function


def calculate_reward(delivery_time, is_on_time, customer_rating):
    if is_on_time:
        reward = 10
        status = "on time"
    else:
        reward = -5
        status = "late"

    reward = reward + customer_rating

    print(f"Delivery took {delivery_time} minutes ({status}), "
          f"rating {customer_rating}/5. Final reward: {reward}")
    return reward


calculate_reward(25, True, 5)
calculate_reward(32, True, 2)
calculate_reward(55, False, 4)
calculate_reward(70, False, 1)
