def greedy_algorithm(items, budget):
    """
    Greedy algorithm that selects items based on the best calorie-to-cost ratio.
    """
    # Calculate calories per cost unit for each item
    ratio_items = []
    for name, data in items.items():
        ratio = data["calories"] / data["cost"]
        ratio_items.append((name, ratio, data["cost"], data["calories"]))

    # Sort items by ratio in descending order
    ratio_items.sort(key=lambda x: x[1], reverse=True)

    total_calories = 0
    selected_items = []
    remaining_budget = budget

    for name, ratio, cost, calories in ratio_items:
        if remaining_budget >= cost:
            remaining_budget -= cost
            total_calories += calories
            selected_items.append(name)

    return {
        "items": selected_items,
        "total_calories": total_calories,
        "remaining_budget": remaining_budget
    }


def dynamic_programming(items, budget):
    """
    Dynamic programming approach to find the optimal set of items 
    to maximize calories within the budget.
    """
    # Transform dictionary to list for indexed access
    item_names = list(items.keys())
    n = len(item_names)
    
    # DP table where dp[i][w] is the max calories with i items and w budget
    dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

    # Build the DP table
    for i in range(1, n + 1):
        name = item_names[i-1]
        cost = items[name]["cost"]
        calories = items[name]["calories"]
        
        for w in range(budget + 1):
            if cost <= w:
                # Max of (don't include item, include item)
                dp[i][w] = max(dp[i-1][w], dp[i-1][w - cost] + calories)
            else:
                # Cannot include item
                dp[i][w] = dp[i-1][w]

    # Backtrack to find the selected items
    selected_items = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i-1][w]:
            name = item_names[i-1]
            selected_items.append(name)
            w -= items[name]["cost"]

    return {
        "items": selected_items,
        "total_calories": dp[n][budget],
        "remaining_budget": w
    }

# =======================================================
# EXECUTION
# =======================================================
if __name__ == "__main__":
    items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350}
    }

    user_budget = 100

    print(f"--- Budget: {user_budget} ---")

    # Greedy results
    greedy_res = greedy_algorithm(items, user_budget)
    print("\n[Greedy Algorithm Results]")
    print(f"Selected: {', '.join(greedy_res['items'])}")
    print(f"Total Calories: {greedy_res['total_calories']}")
    print(f"Remaining Budget: {greedy_res['remaining_budget']}")

    # DP results
    dp_res = dynamic_programming(items, user_budget)
    print("\n[Dynamic Programming Results]")
    print(f"Selected: {', '.join(dp_res['items'])}")
    print(f"Total Calories: {dp_res['total_calories']}")
    print(f"Remaining Budget: {dp_res['remaining_budget']}")