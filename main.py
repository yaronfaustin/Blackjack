# Import libraries

import numpy as np
import random
import matplotlib.pyplot as plt
import statistics
import math

# Import functions
from strategies import (
    always_stand_strategy,
    generate_optimal_strategies,
    random_strategy,
    simple_optimal_strategy,
    hit_until_16_strategy,
    hit_until_18_strategy,
    hit_until_17_strategy,
    fixed_bet_strategy
)

from simulation import (
    strategy_comparison,
    print_comparison_table,
    save_results,
    simulate_blackjack_till_broke,
    compare_strategies_till_broke
)


# Main program


# Compute the expected value and other quanitites for different strategies and different rule sets
# nreps = 5000000
# deck_sizes = [1, 6]


# all_results = []
# for num_decks in deck_sizes:
    
#     for hit_on_soft_17 in [True,False]:

#         print(f"========================================")
#         print(f"Simulating for {num_decks} decks and hit on soft 17 = {hit_on_soft_17}")

#         optimal_strategy, optimal_without_double, optimal_without_split, optimal_without_double_or_split = generate_optimal_strategies(num_decks, hit_on_soft_17)
        
#         strategies = {
#             "Always stand": always_stand_strategy,
#             "Random": random_strategy,
#             "Basic strategy": optimal_strategy,
#             "No splits, no double": optimal_without_double_or_split,
#             "No splits": optimal_without_split,
#             "No double": optimal_without_double,
#             "Hit until 16": hit_until_16_strategy,
#             "Hit until 17": hit_until_17_strategy,
#             "Hit until 18": hit_until_18_strategy
#         }

#         # Compute the expected value of always standing
#         results = strategy_comparison(strategies, nreps, num_decks, hit_on_soft_17, verbose=True)
#         #print_comparison_table(results)

#         all_results = all_results + results
    
# save_results(all_results, "strategy_comparison")

# Simulate a round of blackjack till broke for a given strategy and bet strategy

player_balance = 10
max = 100
nreps = 10000

deck_sizes = [1,6]

tillbroke_results = []
for num_decks in deck_sizes:
    
    for hit_on_soft_17 in [True,False]:

        print(f"========================================")
        print(f"Simulating for {num_decks} decks and hit on soft 17 = {hit_on_soft_17}")

        optimal_strategy, optimal_without_double, optimal_without_split, optimal_without_double_or_split = generate_optimal_strategies(num_decks, hit_on_soft_17)
        
        strategies = {
            "Always stand": always_stand_strategy,
            "Random": random_strategy,
            "Basic strategy": optimal_strategy,
            "No splits, no double": optimal_without_double_or_split,
            "No splits": optimal_without_split,
            "No double": optimal_without_double,
            "Hit until 16": hit_until_16_strategy,
            "Hit until 17": hit_until_17_strategy,
            "Hit until 18": hit_until_18_strategy
        }

        # Compute the expected value of always standing
        results = compare_strategies_till_broke(strategies, player_balance, fixed_bet_strategy, max, nreps, num_decks, hit_on_soft_17, show_trajectories=False)
        #print_comparison_table(results)

        tillbroke_results = tillbroke_results + results
    
save_results(tillbroke_results, "till_broke_comparison")


