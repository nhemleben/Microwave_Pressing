def press_cost(sequence: str) -> int:
    """Cost of entering a digit sequence with penalties for switching digits."""
    if not sequence:
        return 0
    cost = len(sequence)  # base = number of digits
    for a, b in zip(sequence, sequence[1:]):
        if a != b:
            cost += 1  # penalty for switching digit
    return cost

def generate_possible_button_presses(target_time):
    candidate_methods = []

    # Option 1: add-30s button
    if target_time % 30 == 0:
        presses = target_time // 30
        candidate_methods.append((presses, f"{presses}x '+30s'"))

    # Option 2a: quick-start digits 1–5
    if 60 <= target_time <= 300:  # 1–5 minutes
        minutes_only = target_time // 60
        if target_time % 60 == 0 and 1 <= minutes_only <= 5:
            presses = 1
            candidate_methods.append((presses, f"press '{minutes_only}' (quick start)"))

    # Option 2b: normal digit entry
    m, s = divmod(target_time, 60)
    if m > 0:
        digits = f"{m}{s:02d}"  # e.g. 1:05 -> '105'
    else:
        digits = str(s)
    presses = press_cost(digits)
    candidate_methods.append((presses, f"enter '{digits}'"))
    return candidate_methods

# Evaluate candidates for this t
def evalute_candidate_methods(target_time, candidate_methods, best_times, best_methods, best_cost):
    for cost, method in candidate_methods:
        if cost < best_cost:
            best_cost = cost
            best_times = [target_time]
            best_methods = [method]
        elif cost == best_cost:
            if target_time not in best_times:
                best_times.append(target_time)
            if method not in best_methods:
                best_methods.append(method)
    return best_times, best_methods, best_cost

def min_button_presses(minutes, seconds, tolerance=0.1):
    target = minutes * 60 + seconds
    lower = int(target * (1 - tolerance))
    upper = int(target * (1 + tolerance))

    best_cost = float("inf")
    best_times = []
    best_methods = []

    for target_time in range(lower, upper + 1):
        candidate_methods = generate_possible_button_presses(target_time)
        best_times, best_methods, best_cost = evalute_candidate_methods(target_time, candidate_methods, best_times, best_methods, best_cost)
        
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
