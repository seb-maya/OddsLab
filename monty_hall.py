import random


def simulate_monty_hall(num_trials):
    stay_wins = 0
    switch_wins = 0

    for _ in range(num_trials):
        car = random.randint(0, 2)
        choice = random.randint(0, 2)

        if choice == car:
            stay_wins += 1
        else:
            switch_wins += 1

    stay_wins_rate = (stay_wins / num_trials) * 100
    switch_wins_rate = (switch_wins / num_trials) * 100
    return stay_wins_rate, switch_wins_rate