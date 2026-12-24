import random


def simulate_ev_dice(threshold, num_trials):
    total_payout = 0

    for _ in range(num_trials):
        roll = random.randint(1, 6)
        if roll < threshold:
            roll = random.randint(1, 6)
        total_payout += roll

    avg_payout = total_payout / num_trials
    return avg_payout