import random


def simulate_coin_sequence(target, num_trials):
    total_flips = 0

    for _ in range(num_trials):
        flips = ""
        while not flips.endswith(target):
            flips += random.choice(["H", "T"])
        total_flips += len(flips)

    avg_flips = total_flips / num_trials
    return avg_flips