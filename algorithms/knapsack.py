"""0/1 knapsack dynamic programming for parcel selection."""
def select_parcels(parcels, capacity):
    """
    Maximize total parcel value without exceeding capacity.
    Returns (selected_parcels, total_weight, total_value, dp_table).
    """
    n = len(parcels)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        weight, value = int(parcels[i-1]["weight"]), int(parcels[i-1]["value"])
        for cap in range(capacity + 1):
            dp[i][cap] = dp[i-1][cap]
            if weight <= cap:
                dp[i][cap] = max(dp[i][cap], value + dp[i-1][cap-weight])
    selected, cap = [], capacity
    for i in range(n, 0, -1):
        if dp[i][cap] != dp[i-1][cap]:
            parcel = parcels[i-1]
            selected.append(parcel)
            cap -= int(parcel["weight"])
    selected.reverse()
    return selected, sum(int(p["weight"]) for p in selected), sum(int(p["value"]) for p in selected), dp
