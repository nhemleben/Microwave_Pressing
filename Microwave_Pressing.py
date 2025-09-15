def press_cost(sequence: str) -> int:
    """Cost of entering a digit sequence with penalties for switching digits."""
    if not sequence:
        return 0
    cost = len(sequence)  # base = number of digits
    for a, b in zip(sequence, sequence[1:]):
        if a != b:
            cost += 1  # penalty for switching digit
    return cost


def min_button_presses(minutes, seconds, tolerance=0.1):
    target = minutes * 60 + seconds
    lower = int(target * (1 - tolerance))
    upper = int(target * (1 + tolerance))

    best_cost = float("inf")
    best_times = []
    best_methods = []

    for t in range(lower, upper + 1):
        candidate_methods = []

        # Option 1: add-30s button
        if t % 30 == 0:
            presses = t // 30
            candidate_methods.append((presses, f"{presses}x '+30s'"))

        # Option 2a: quick-start digits 1–5
        if 60 <= t <= 300:  # 1–5 minutes
            minutes_only = t // 60
            if t % 60 == 0 and 1 <= minutes_only <= 5:
                presses = 1
                candidate_methods.append((presses, f"press '{minutes_only}' (quick start)"))

        # Option 2b: normal digit entry
        m, s = divmod(t, 60)
        if m > 0:
            digits = f"{m}{s:02d}"  # e.g. 1:05 -> '105'
        else:
            digits = str(s)
        presses = press_cost(digits)
        candidate_methods.append((presses, f"enter '{digits}'"))

        # Evaluate candidates for this t
        for cost, method in candidate_methods:
            if cost < best_cost:
                best_cost = cost
                best_times = [t]
                best_methods = [method]
            elif cost == best_cost:
                if t not in best_times:
                    best_times.append(t)
                if method not in best_methods:
                    best_methods.append(method)

    return {
        "requested": minutes * 60 + seconds,
        "accepted_times": sorted(best_times),
        "methods": best_methods,
        "cost": best_cost
    }


# Examples
print(min_button_presses(1, 0))    # should include quick-start '1'
print(min_button_presses(1, 30))   # tie between 'enter 90' and 3x +30s
print(min_button_presses(3, 0))    # quick-start '3'
print(min_button_presses(6, 0))    # digit entry only
