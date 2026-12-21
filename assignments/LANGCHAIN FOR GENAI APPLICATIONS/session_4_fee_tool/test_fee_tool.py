"""Session 4, Task 3: 5 assert tests with exact expected totals. Run: python test_fee_tool.py"""
from fee_tool import calculate_fee

# Maths Foundation Rs 2000/month, Science Booster Rs 2500/month, English Speaking Basics Rs 1250/month

# 1. no discount: 2000 x 1
assert calculate_fee("Maths Foundation", 1, 0) == 2000
# 2. sibling discount only (10%): 2000 x 2 = 4000 -> 3600
assert calculate_fee("Maths Foundation", 2, 1) == 3600
# 3. 3+ months only (5%): 2500 x 3 = 7500 -> 7125
assert calculate_fee("Science Booster", 3, 0) == 7125
# 4. both discounts add up (15%) and apply once: 2500 x 6 = 15000 -> 12750
assert calculate_fee("Science Booster", 6, 2) == 12750
# 5. rounding to a whole rupee, .5 rounds up: 1250 x 3 = 3750 -> 5% off = 3562.5 -> 3563
assert calculate_fee("English Speaking Basics", 3, 0) == 3563

print("All 5 tests passed")
