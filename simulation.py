import statistics
import math
import matplotlib.pyplot as plt
import csv
import numpy as np
import random
import os

from datetime import datetime

from game import blackjack_game, apply_results

random.seed(12345)  # Set a seed for reproducibility

# Play till broke game
def blackjack_till_broke(player_balance, bet_strategy, strategy, max, verbose = True, num_decks = 1, hit_on_soft_17 = False):
    if verbose: print("===================================")
    if verbose: print("=========BLACKJACK GAME============")
    if verbose: print("===================================")

    round = 0
    balance_tracker = [0] * max
    
    while player_balance > 0 and round < max:
    
        if verbose: print("===================================")
        if verbose: print(f"Your current balance is: ${player_balance}.")
        bet_amount = bet_strategy(player_balance)
        result, player_balance, bet_amounts = blackjack_game(player_balance, bet_amount, strategy, False, verbose, num_decks, hit_on_soft_17)

        # Show me the money
        for i  in range(len(result)):
            if len(result) > 1:
                if verbose: print(f"Results for hand {i+1}:")
            player_balance = apply_results(result[i], player_balance, bet_amounts[i], verbose)

        balance_tracker[round] = player_balance
        round += 1
    
    return(balance_tracker, player_balance)

def simulate_blackjack_till_broke(player_balance, bet_strategy, strategy, max, nreps, num_decks = 1, hit_on_soft_17 = False, show_trajectories = True):

    if show_trajectories:
        print(f"Simulating {strategy.__name__} strategy for {nreps} repetitions, with a maximum of {max} rounds per repetition.")

    final_balances = [0] * nreps
    trajectories = []

    for i in range(nreps):
        
        balance_tracker, final_balance = blackjack_till_broke(
            player_balance,
            bet_strategy,
            strategy,
            max,
            False,
            num_decks,
            hit_on_soft_17
        )

        final_balances[i] = final_balance
        if show_trajectories:
            trajectories.append(balance_tracker)

    if show_trajectories:
        # Create results folder if it doesn't exist
        os.makedirs("results", exist_ok=True)

        # Create a descriptive filename
        strategy_name = strategy.__name__.replace("_", "-")
        rules = f"{num_decks}deck_{'H17' if hit_on_soft_17 else 'S17'}"

        # Plot all the trajectories
        plt.figure()
        for i in range(nreps):
            plt.plot(trajectories[i])

        plt.xlabel("Number of games")
        plt.ylabel("Balance ($)")
        plt.title(f"Blackjack Balance Over Time - {strategy_name}")
        plt.savefig(f"results/bankroll_trajectories_{strategy_name}_{rules}.png",
                    bbox_inches="tight")
        plt.show()
        plt.close()

        # Plot the distribution of final balances
        plt.figure()
        plt.hist(final_balances, bins=20, edgecolor="black")

        plt.xlabel("Final Balance ($)")
        plt.ylabel("Frequency")
        plt.title(f"Distribution of Final Balances - {strategy_name}")

        plt.savefig(f"results/bankroll_histogram_{strategy_name}_{rules}.png",
                    bbox_inches="tight")
        plt.show()
        plt.close()

    # print("===================================")

    # Convert to numpy array
    final_balances = np.array(final_balances)

    # Final bankroll statistics
    mean_balance = np.mean(final_balances)
    median_balance = np.median(final_balances)
    std_balance = np.std(final_balances, ddof=1)

    min_balance = np.min(final_balances)
    max_balance = np.max(final_balances)

    percentile_5 = np.percentile(final_balances, 5)
    percentile_95 = np.percentile(final_balances, 95)

    # Risk statistics
    prop_broke = np.mean(final_balances <= 0)
    prop_ahead = np.mean(final_balances > player_balance)
    prop_lost_half = np.mean(final_balances <= player_balance / 2)

    # Conditional averages
    broke_balances = final_balances[final_balances <= 0]
    surviving_balances = final_balances[final_balances > 0]

    mean_broke = np.mean(broke_balances) if len(broke_balances) > 0 else np.nan
    mean_surviving = np.mean(surviving_balances) if len(surviving_balances) > 0 else np.nan


    # print(f"Mean final balance: ${mean_balance:.2f}")
    # print(f"Median final balance: ${median_balance:.2f}")
    # print(f"Standard deviation: ${std_balance:.2f}")
    # print(f"Minimum final balance: ${min_balance:.2f}")
    # print(f"Maximum final balance: ${max_balance:.2f}")
    # print(f"5th percentile: ${percentile_5:.2f}")
    # print(f"95th percentile: ${percentile_95:.2f}")

    # print(f"Probability of ruin: {prop_broke:.2%}")
    # print(f"Probability of finishing ahead: {prop_ahead:.2%}")
    # print(f"Probability of losing at least half: {prop_lost_half:.2%}")

    # print(f"Mean balance when broke: ${mean_broke:.2f}")
    # print(f"Mean balance when surviving: ${mean_surviving:.2f}")

    return(mean_balance, median_balance, std_balance, min_balance, max_balance, percentile_5, percentile_95, prop_broke, prop_ahead, prop_lost_half, mean_broke, mean_surviving)

def compare_strategies_till_broke(strategies, player_balance, bet_strategy, max, nreps, num_decks = 1, hit_on_soft_17 = False, show_trajectories = False):
    results = []

    for name, strategy in strategies.items():
        print(f"Simulating {name} strategy for {nreps} repetitions, with a maximum of {max} rounds per repetition.")
        mean_balance, median_balance, std_balance, min_balance, max_balance, percentile_5, percentile_95, prop_broke, prop_ahead, prop_lost_half, mean_broke, mean_surviving = simulate_blackjack_till_broke(player_balance, bet_strategy, strategy, max, nreps, num_decks, hit_on_soft_17, show_trajectories)

        results.append({
            "Strategy": name,
            "Mean Final Balance": mean_balance,
            "Median Final Balance": median_balance,
            "Std Dev Final Balance": std_balance,
            "Min Final Balance": min_balance,
            "Max Final Balance": max_balance,
            "5th Percentile": percentile_5,
            "95th Percentile": percentile_95,
            "Probability of Ruin": prop_broke,
            "Probability of Finishing Ahead": prop_ahead,
            "Probability of Losing at Least Half": prop_lost_half,
            "Mean Balance When Broke": mean_broke,
            "Mean Balance When Surviving": mean_surviving,
            "Number of Simulations": nreps,
            "Number of Decks": num_decks,
            "Hit on Soft 17": hit_on_soft_17
        })

    return results

# Simulate strategy for summary stats
def simulate_strategy(strategy, nreps, num_decks=1, hit_on_soft_17=False):

    wins = 0
    losses = 0
    blackjacks = 0
    pushes = 0
    exp_val = 0
    profits = [0] * nreps
    wagers = [0] * nreps

    for j in range(nreps):
        result, player_balance, bet_amounts =  blackjack_game(100, 1, strategy, True, False, num_decks, hit_on_soft_17)
        for i in range(len(result)):
            wagers[j] += bet_amounts[i]
            if result[i] == "win":
                profits[j] += bet_amounts[i]
                wins += 1
            elif result[i] == "lose":
                profits[j] -= bet_amounts[i]
                losses += 1
            elif result[i] == "blackjack":
                profits[j] += bet_amounts[i] * 1.5
                blackjacks += 1
            else:
                pushes += 1

    total_hands = wins + losses + blackjacks + pushes

    win_rate = wins / total_hands
    loss_rate = losses / total_hands
    blackjack_rate = blackjacks / total_hands
    push_rate = pushes / total_hands

    exp_val = sum(profits) / nreps

    profit_per_bet_wagered = sum(profits) / sum(wagers)

    se = statistics.stdev(profits) / math.sqrt(nreps)

    confint = (exp_val - 1.959964 * se, exp_val + 1.959964 * se)

    mean_wager = sum(wagers) / nreps

    mean_hands = total_hands / nreps

    return(exp_val, profit_per_bet_wagered, win_rate, loss_rate, blackjack_rate, push_rate, confint, mean_wager, mean_hands)

def strategy_comparison(strategies, nreps, num_decks=1, hit_on_soft_17=False, verbose=True):
    results = []

    for name, strat in strategies.items():
        if verbose:
            print(f"Simulating {name} strategy for {nreps} repetitions, with {num_decks} decks and hit_on_soft_17={hit_on_soft_17}.")
        exp_val, profit_per_bet_wagered, win_rate, loss_rate, blackjack_rate, push_rate, confint, mean_wager, mean_hands = simulate_strategy(strat, nreps, num_decks, hit_on_soft_17)

        results.append({
            "Strategy": name,
            "Expected Value": exp_val,
            "Profit per Dollar Wagered": profit_per_bet_wagered,
            "Lower": confint[0],
            "Upper": confint[1],
            "Win Rate": win_rate,
            "Loss Rate": loss_rate,
            "Blackjack Rate": blackjack_rate,
            "Push Rate": push_rate,
            "Mean Wager": mean_wager,
            "Mean Hands": mean_hands,
            "Number of Simulations": nreps,
            "Number of Decks": num_decks,
            "Hit on Soft 17": hit_on_soft_17
        })

    return results

def print_comparison_table(results):

    print(f"{'Strategy':<20} {'EV':>12} {'L':>12}{'U':>12}{'Win':>10} {'Loss':>10} {'Blackjack':>12} {'Push':>10}")
    print("-" * 78)

    for result in results:
        print(
            f"{result['Strategy']:<20}"
            f"{result['Expected Value']:>12.4f}"
            f"{result['Lower']:>12.4f}"
            f"{result['Upper']:>12.4f}"
            f"{result['Win Rate']:>9.2%}"
            f"{result['Loss Rate']:>9.2%}"
            f"{result['Blackjack Rate']:>11.2%}"
            f"{result['Push Rate']:>9.2%}"
        )


def save_results(results, filename):
    
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S") # Pull the date and time
    
    filepath = f"results/{filename}_{timestamp}.csv"

    with open(filepath, "w", newline="") as file:
        fieldnames = results[0].keys()

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(results)


