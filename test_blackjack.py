
import numpy as np
from unittest.mock import patch

import game
from cards import hand_value, is_pair, is_soft
from strategies import always_stand_strategy


# --------------------------------------------------
# Helper function: force a predetermined card order
# --------------------------------------------------

def make_scripted_draw(cards):
    cards = list(cards)

    def scripted_draw(deck):
        card = cards.pop(0)

        if card not in deck:
            raise ValueError(f"Card {card} is not in the remaining deck!")

        deck = np.delete(deck, np.where(deck == card)[0][0])
        return card, deck

    return scripted_draw


def run_game(draw_sequence, strategy=always_stand_strategy,
             balance=100, bet=1, allow_negative=True):

    with patch("game.draw_card",
               side_effect=make_scripted_draw(draw_sequence)):

        return game.blackjack_game(
            balance, bet, strategy, allow_negative, False
        )


# --------------------------------------------------
# Test 1: Dealer busts, player wins
# --------------------------------------------------

result, balance, bets = run_game([10, 9, 6, 23, 19])

assert result == ["win"]
assert balance == 100
assert bets == [1]

print("Test 1 passed: Dealer bust")


# --------------------------------------------------
# Test 2: Player natural blackjack
# --------------------------------------------------

result, balance, bets = run_game([1, 13, 10, 20])

assert result == ["blackjack"]
assert game.apply_results(result[0], balance, bets[0], False) == 101.5

print("Test 2 passed: Player natural blackjack and payout")


# --------------------------------------------------
# Test 3: Dealer natural blackjack
# --------------------------------------------------

result, balance, bets = run_game([10, 9, 1, 13])

assert result == ["lose"]
assert game.apply_results(result[0], balance, bets[0], False) == 99

print("Test 3 passed: Dealer natural blackjack")


# --------------------------------------------------
# Test 4: Both player and dealer have blackjack
# --------------------------------------------------

result, balance, bets = run_game([1, 13, 14, 10])

assert result == ["tie"]
assert game.apply_results(result[0], balance, bets[0], False) == 100

print("Test 4 passed: Blackjack push")


# --------------------------------------------------
# Test 5: Player busts
# --------------------------------------------------

def always_hit(hand, dealer_card1, can_split=True, can_double=True):
    return "H"

result, balance, bets = run_game(
    [10, 9, 6, 20, 5],
    strategy=always_hit
)

assert result == ["lose"]

print("Test 5 passed: Player bust")


# --------------------------------------------------
# Test 6: Player wins without dealer busting
# --------------------------------------------------

result, balance, bets = run_game([10, 9, 6, 20, 18])

assert result == ["win"]

print("Test 6 passed: Player beats dealer")


# --------------------------------------------------
# Test 7: Equal totals result in a push
# --------------------------------------------------


result, balance, bets = run_game([10, 9, 6, 20, 19])

assert result == ["tie"]

print("Test 7 passed: Equal totals")


# --------------------------------------------------
# Test 8: Double down
# --------------------------------------------------

def always_double(hand, dealer_card1, can_split=True, can_double=True):
    return "D" if can_double else "H"


result, balance, bets = run_game(
    [5, 6, 19, 20, 10, 36],
    strategy=always_double
)

assert result == ["win"]
assert bets == [2]

print("Test 8 passed: Double down")


# --------------------------------------------------
# Test 9: Split a pair
# --------------------------------------------------

def always_split(hand, dealer_card1, can_split=True, can_double=True):
    return "X" if can_split else "S"


result, balance, bets = run_game(
    [2, 15, 6, 20, 3, 4, 10, 11],
    strategy=always_split
)

assert len(result) == 2
assert len(bets) == 2
assert bets == [1, 1]

print("Test 9 passed: Splitting")


# --------------------------------------------------
# Test 10: Card and hand calculations
# --------------------------------------------------

assert hand_value([1, 10]) == 21
assert hand_value([1, 10, 20]) == 18
assert hand_value([1, 14]) == 12
assert hand_value([10, 23]) == 20

assert is_pair([2, 15])
assert not is_pair([10, 24])

assert is_soft([1, 6])
assert not is_soft([1, 10, 20])

print("Test 10 passed: Card and hand calculations")


# --------------------------------------------------
# Test 11: Apply all possible result types
# --------------------------------------------------

assert game.apply_results("win", 100, 2, False) == 102
assert game.apply_results("lose", 100, 2, False) == 98
assert game.apply_results("blackjack", 100, 2, False) == 103
assert game.apply_results("tie", 100, 2, False) == 100

print("Test 11 passed: Profit and loss accounting")

# --------------------------------------------------
# Test 12: Split hands have independent outcomes
# --------------------------------------------------

result, balance, bets = run_game(
    [8, 21, 10, 20, 23, 22],
    strategy=always_split
)

assert result == ["win", "tie"]
assert bets == [1, 1]

print("Test 12 passed: Independent split-hand outcomes")


# --------------------------------------------------
# Test 13: Dealer stands on soft 17
# --------------------------------------------------

result, balance, bets = run_game([10, 9, 1, 6])

assert result == ["win"]

print("Test 13 passed: Dealer stands on soft 17")


# --------------------------------------------------
# Test 14: 21 after hitting is not natural blackjack
# --------------------------------------------------

result, balance, bets = run_game(
    [10, 5, 20, 21, 19, 18],
    strategy=always_hit
)

assert result == ["win"]
assert game.apply_results(result[0], balance, bets[0], False) == 101

print("Test 14 passed: 21 after hitting is not natural blackjack")


# --------------------------------------------------
# Additional card and hand calculations
# --------------------------------------------------

assert hand_value([1, 14, 27]) == 13
assert hand_value([1, 14, 10]) == 12
assert is_soft([1, 14])
assert not is_soft([1, 14, 10])

print("Additional Ace calculations passed")


# --------------------------------------------------
# Test 15: Split Aces receive only one additional card
# --------------------------------------------------


def count_split_strategy_calls():
    calls = []

    def strategy(hand, dealer_card1, can_split=True, can_double=True):
        calls.append(hand.copy())
        return "X" if can_split else "S"

    return strategy, calls


strategy, calls = count_split_strategy_calls()

result, balance, bets = run_game(
    [1, 14, 10, 20, 23, 24],
    strategy=strategy
)
assert result == ["win", "win"]
assert bets == [1, 1]
assert len(calls) == 1

print("Test 15 passed: Split Aces receive one card only")

# Test 16: Cannot afford to double

double_flags = []

def cannot_afford_double_strategy(hand, dealer_card1, can_split=True, can_double=True):
    double_flags.append(can_double)

    if len(hand) == 2 and not can_double:
        return "H"
    return "S"

result, balance, bets = run_game(
    [5, 6, 10, 20, 2],
    strategy=cannot_afford_double_strategy,
    balance=10,
    bet=10,
    allow_negative=False
)

assert result == ["lose"]
assert bets == [10]
assert double_flags == [False, False]

print("Test 16 passed: Cannot double without sufficient funds")


# Test 17: Cannot afford to split

split_flags = []

def cannot_afford_split_strategy(hand, dealer_card1, can_split=True, can_double=True):
    split_flags.append(can_split)

    if len(hand) == 2 and is_pair(hand):
        return "X" if can_split else "S"
    return "S"

result, balance, bets = run_game(
    [8, 21, 10, 20],
    strategy=cannot_afford_split_strategy,
    balance=10,
    bet=10,
    allow_negative=False
)

assert result == ["lose"]
assert bets == [10]
assert split_flags == [False]

print("Test 17 passed: Cannot split without sufficient funds")


# Test 18: Split and double one hand

def split_double_one_strategy(hand, dealer_card1, can_split=True, can_double=True):
    if is_pair(hand):
        return "X"
    elif hand[1] == 2:
        return "D"
    else:
        return "S"

result, balance, bets = run_game(
    [8, 21, 10, 20, 2, 36, 3],
    strategy=split_double_one_strategy,
    balance=30,
    bet=10,
    allow_negative=False
)

assert result == ["win", "lose"]
assert bets == [20, 10]

final_balance = balance
for i in range(len(result)):
    final_balance = game.apply_results(result[i], final_balance, bets[i], verbose=False)

assert final_balance == 40

print("Test 18 passed: Split and double one hand")


# Test 19: Split and double both hands

def split_double_both_strategy(hand, dealer_card1, can_split=True, can_double=True):
    if is_pair(hand):
        return "X"
    elif can_double:
        return "D"
    else:
        return "S"

result, balance, bets = run_game(
    [8, 21, 10, 20, 2, 36, 3, 37],
    strategy=split_double_both_strategy,
    balance=40,
    bet=10,
    allow_negative=False
)

assert result == ["win", "win"]
assert bets == [20, 20]

final_balance = balance
for i in range(len(result)):
    final_balance = game.apply_results(result[i], final_balance, bets[i], verbose=False)

assert final_balance == 80

print("Test 19 passed: Split and double both hands")

# --------------------------------------------------
# Test 20: Resplitting a pair
# --------------------------------------------------

def resplit_strategy(hand, dealer_card1, can_split=True, can_double=True):
    if is_pair(hand) and can_split:
        return "X"
    return "S"


result, balance, bets = run_game(
    [8, 21, 10, 20, 34, 2, 3, 4],
    strategy=resplit_strategy,
    balance=100,
    bet=10,
    allow_negative=False
)

assert result == ["lose", "lose", "lose"]
assert bets == [10, 10, 10]

final_balance = balance
for i in range(len(result)):
    final_balance = game.apply_results(
        result[i], final_balance, bets[i], verbose=False
    )

assert final_balance == 70

print("Test 20 passed: Resplitting a pair")


# --------------------------------------------------
# Test 21: Cannot afford to resplit
# --------------------------------------------------

def no_funds_resplit_strategy(hand, dealer_card1, can_split=True, can_double=True):
    if is_pair(hand) and can_split:
        return "X"
    return "S"


result, balance, bets = run_game(
    [8, 21, 10, 20, 34, 3],
    strategy=no_funds_resplit_strategy,
    balance=20,
    bet=10,
    allow_negative=False
)

assert result == ["lose", "lose"]
assert bets == [10, 10]

final_balance = balance
for i in range(len(result)):
    final_balance = game.apply_results(
        result[i], final_balance, bets[i], verbose=False
    )

assert final_balance == 0

print("Test 21 passed: Cannot resplit without sufficient funds")


# --------------------------------------------------
# Test 22: Invalid double action with insufficient funds
# --------------------------------------------------

def force_double_strategy(hand, dealer_card1, can_split=True, can_double=True):
    if len(hand) == 2:
        return "D"
    return "S"


result, balance, bets = run_game(
    [5, 6, 10, 20, 2],
    strategy=force_double_strategy,
    balance=10,
    bet=10,
    allow_negative=False
)

assert result == ["lose"]
assert bets == [10]

print("Test 22 passed: Unaffordable double defaults to hit")


# --------------------------------------------------
# Test 23: Invalid split action with insufficient funds
# --------------------------------------------------

def force_split_strategy(hand, dealer_card1, can_split=True, can_double=True):
    if is_pair(hand):
        return "X"
    return "S"


result, balance, bets = run_game(
    [8, 21, 10, 20, 2],
    strategy=force_split_strategy,
    balance=10,
    bet=10,
    allow_negative=False
)

assert result == ["win"]
assert bets == [10]

print("Test 23 passed: Unaffordable split defaults to hit")


# --------------------------------------------------
# Test 24: Player loses their entire bankroll
# --------------------------------------------------

result, balance, bets = run_game(
    [5, 6, 10, 20],
    balance=10,
    bet=10,
    allow_negative=False
)

assert result == ["lose"]
assert bets == [10]

final_balance = game.apply_results(
    result[0], balance, bets[0], verbose=False
)

assert final_balance == 0

print("Test 24 passed: Bankroll reaches zero")


# --------------------------------------------------
# Test 25: Allow negative balance when doubling
# --------------------------------------------------

def always_double_strategy(hand, dealer_card1, can_split=True, can_double=True):
    return "D" if len(hand) == 2 else "S"


result, balance, bets = run_game(
    [5, 6, 10, 20, 36],
    strategy=always_double_strategy,
    balance=10,
    bet=10,
    allow_negative=True
)

assert result == ["win"]
assert bets == [20]

final_balance = game.apply_results(
    result[0], balance, bets[0], verbose=False
)

assert final_balance == 30

print("Test 25 passed: Doubling allowed with negative balance enabled")

# Test 26: Maximum of four hands
def test_max_four_hands():
    cards = iter([
        8, 8,       # Initial player pair
        6, 10,      # Dealer starts with 16
        8, 8,       # First split: both hands receive an 8
        8, 8,       # Further splits
        8, 8,
        10          # Dealer draws to 20
    ])

    def scripted_draw(deck):
        return next(cards), deck

    def always_split(hand, dealer_card1, can_split=True, can_double=True):
        if can_split:
            return "X"
        return "S"

    original_draw = game.draw_card
    game.draw_card = scripted_draw

    try:
        result, balance, bet_amounts = game.blackjack_game(
            100, 1, always_split, True, False
        )

        assert len(bet_amounts) == 4, (
            f"Expected 4 hands, but got {len(bet_amounts)}"
        )

        assert len(result) == 4, (
            f"Expected 4 results, but got {len(result)}"
        )

        print("Test 26 passed: Maximum of four hands enforced.")

    finally:
        game.draw_card = original_draw
test_max_four_hands()

# --------------------------------------------------
# Final summary
# --------------------------------------------------

print("\nAll diagnostic tests passed!")
