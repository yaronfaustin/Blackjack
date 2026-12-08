import random

from cards import hand_value, is_pair, is_soft

# Define strategies for players

# Player input functions
def input_action(hand, dealer_card1, can_split=True, can_double=True):
    action = ""
    
    if not can_double and not can_split:
        while action not in ["H", "S"]:
            print("Invalid input. Please enter H or S.")
            action = input("Hit or Stand? (H/S): ").upper()
    elif can_double and not can_split:
        while action not in ["H", "S", "D"]:
            print("Invalid input. Please enter H, S, or D.")
            action = input("Hit, Stand, or Double? (H/S/D): ").upper()
    elif can_double and can_split:
        while action not in ["H", "S", "D", "X"]:
            print("Invalid input. Please enter H, S, D, or X.")
            action = input("Hit, Stand, Double, or Split? (H/S/D/X): ").upper()
    
    return(action) 

def input_bet(player_balance):
    while True:
        try:
            bet_amount = int(input("Enter your bet amount: "))
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue
        if bet_amount > player_balance:
            print("You cannot bet more than your current balance.")
            continue
        elif bet_amount <= 0:
            print("You must bet a positive amount.")
            continue
        else:
            return(bet_amount)

# Fixed Strategies

def always_stand_strategy(hand, dealer_card1, can_split=True, can_double=True):
    return "S"  # Always stand

def fixed_bet_strategy(player_balance):
    bet_amount = 1
    if bet_amount > player_balance:
        bet_amount = player_balance
    return bet_amount

# Random strategies

def random_strategy(hand, dealer_card1, can_split=True, can_double=True):
    
    if not can_double and not can_split:
        action = random.choice(["H", "S"])
    elif can_double and not can_split:
        action = random.choice(["H", "S", "D"])
    elif can_double and can_split:
        action = random.choice(["H", "S", "D", "X"])
    
    return(action)


# Simple optimal 1 deck S 17

hard_1d_s17 = {
    2:  "H H H H H H H H H H",
    3:  "H H H H H H H H H H",
    4:  "H H H H H H H H H H",
    5:  "H H H H H H H H H H",
    6:  "H H H H H H H H H H",
    7:  "H H H H H H H H H H",
    8:  "H H H D D H H H H H",
    9:  "D D D D D H H H H H",
    10: "D D D D D D D D H H",
    11: "D D D D D D D D D D",
    12: "H H S S S H H H H H",
    13: "S S S S S H H H H H",
    14: "S S S S S H H H H H",
    15: "S S S S S H H H H H",
    16: "S S S S S H H H H H",
    17: "S S S S S S S S S S",
    18: "S S S S S S S S S S",
    19: "S S S S S S S S S S",
    20: "S S S S S S S S S S",
    21: "S S S S S S S S S S"
}

soft_1d_s17 = {
    12: "H H H D D H H H H H", # A,A (if too broke to split lol)
    13: "H H D D D H H H H H",  # A,2
    14: "H H D D D H H H H H",  # A,3
    15: "H H D D D H H H H H",  # A,4
    16: "H H D D D H H H H H",  # A,5
    17: "D D D D D H H H H H",  # A,6
    18: "S D D D D S S H H S", # A,7
    19: "S S S S D S S S S S",  # A,8
    20: "S S S S S S S S S S",   # A,9
    21: "S S S S S S S S S S"    # A,10
}

pair_1d_s17 = {
    2:  "X X X X X X H H H H",
    3:  "X X X X X X X H H H",
    4:  "H H X X X H H H H H",
    5:  "D D D D D D D D H H",
    6:  "X X X X X X H H H H",
    7:  "X X X X X X X H S H",
    8:  "X X X X X X X X X X",
    9:  "X X X X X S X X S S",
    10: "S S S S S S S S S S",
    11: "X X X X X X X X X X" # cannot use the total value since two aces = two sixes
}

# 1 deck H17 strategy tables
hard_1d_h17 = {
    2:  "H H H H H H H H H H",
    3:  "H H H H H H H H H H",
    4:  "H H H H H H H H H H",
    5:  "H H H H H H H H H H",
    6:  "H H H H H H H H H H",
    7:  "H H H H H H H H H H",
    8:  "H H H D D H H H H H",
    9:  "D D D D D H H H H H",
    10: "D D D D D D D D H H",
    11: "D D D D D D D D D D",
    12: "H H S S S H H H H H",
    13: "S S S S S H H H H H",
    14: "S S S S S H H H H H",
    15: "S S S S S H H H H H",
    16: "S S S S S H H H H H",
    17: "S S S S S S S S S S",
    18: "S S S S S S S S S S",
    19: "S S S S S S S S S S",
    20: "S S S S S S S S S S",
    21: "S S S S S S S S S S"
}

soft_1d_h17 = {
    12: "H H H D D H H H H H", # A,A (if too broke to split lol)
    13: "H H D D D H H H H H",  # A,2
    14: "H H D D D H H H H H",  # A,3
    15: "H H D D D H H H H H",  # A,4
    16: "H H D D D H H H H H",  # A,5
    17: "D D D D D H H H H H",  # A,6
    18: "S D D D D S S H H H", # A,7
    19: "S S S S D S S S S S",  # A,8
    20: "S S S S S S S S S S",   # A,9
    21: "S S S S S S S S S S"    # A,10
}

pair_1d_h17 = {
    2:  "X X X X X X H H H H",
    3:  "X X X X X X X H H H",
    4:  "H H X X X H H H H H",
    5:  "D D D D D D D D H H",
    6:  "X X X X X X H H H H",
    7:  "X X X X X X X H S H",
    8:  "X X X X X X X X X X",
    9:  "X X X X X S X X S X",
    10: "S S S S S S S S S S",
    11: "X X X X X X X X X X" # cannot use the total value since two aces = two sixes
}

# 6 deck S17 strategy tables

hard_6d_s17 = {
    2:  "H H H H H H H H H H",
    3:  "H H H H H H H H H H",
    4:  "H H H H H H H H H H",
    5:  "H H H H H H H H H H",
    6:  "H H H H H H H H H H",
    7:  "H H H H H H H H H H",
    8:  "H H H H H H H H H H",
    9:  "H D D D D H H H H H",
    10: "D D D D D D D D H H",
    11: "D D D D D D D D D H",
    12: "H H S S S H H H H H",
    13: "S S S S S H H H H H",
    14: "S S S S S H H H H H",
    15: "S S S S S H H H H H",
    16: "S S S S S H H H H H",
    17: "S S S S S S S S S S",
    18: "S S S S S S S S S S",
    19: "S S S S S S S S S S",
    20: "S S S S S S S S S S",
    21: "S S S S S S S S S S"
}

soft_6d_s17 = {
    12: "H H H H D H H H H H", # A,A (if too broke to split lol)
    13: "H H H D D H H H H H",  # A,2
    14: "H H H D D H H H H H",  # A,3
    15: "H H D D D H H H H H",  # A,4
    16: "H H D D D H H H H H",  # A,5
    17: "H D D D D H H H H H",  # A,6
    18: "S D D D D S S H H H", # A,7
    19: "S S S S S S S S S S",  # A,8
    20: "S S S S S S S S S S",   # A,9
    21: "S S S S S S S S S S"    # A,10
}

pair_6d_s17 = {
    2:  "X X X X X X H H H H",
    3:  "X X X X X X H H H H",
    4:  "H H H X X H H H H H",
    5:  "D D D D D D D D H H",
    6:  "X X X X X H H H H H",
    7:  "X X X X X X H H H H",
    8:  "X X X X X X X X X X",
    9:  "X X X X X S X X S S",
    10: "S S S S S S S S S S",
    11: "X X X X X X X X X X" # cannot use the total value since two aces = two sixes
}

# 6 deck H17 strategy tables

hard_6d_h17 = {
    2:  "H H H H H H H H H H",
    3:  "H H H H H H H H H H",
    4:  "H H H H H H H H H H",
    5:  "H H H H H H H H H H",
    6:  "H H H H H H H H H H",
    7:  "H H H H H H H H H H",
    8:  "H H H H H H H H H H",
    9:  "H D D D D H H H H H",
    10: "D D D D D D D D H H",
    11: "D D D D D D D D D D",
    12: "H H S S S H H H H H",
    13: "S S S S S H H H H H",
    14: "S S S S S H H H H H",
    15: "S S S S S H H H H H",
    16: "S S S S S H H H H H",
    17: "S S S S S S S S S S",
    18: "S S S S S S S S S S",
    19: "S S S S S S S S S S",
    20: "S S S S S S S S S S",
    21: "S S S S S S S S S S"
}

soft_6d_h17 = {
    12: "H H H H D H H H H H", # A,A (if too broke to split lol)
    13: "H H H D D H H H H H",  # A,2
    14: "H H H D D H H H H H",  # A,3
    15: "H H D D D H H H H H",  # A,4
    16: "H H D D D H H H H H",  # A,5
    17: "H D D D D H H H H H",  # A,6
    18: "D D D D D S S H H H", # A,7
    19: "S S S S D S S S S S",  # A,8
    20: "S S S S S S S S S S",   # A,9
    21: "S S S S S S S S S S"    # A,10
}

pair_6d_h17 = {
    2:  "X X X X X X H H H H",
    3:  "X X X X X X H H H H",
    4:  "H H H X X H H H H H",
    5:  "D D D D D D D D H H",
    6:  "X X X X X H H H H H",
    7:  "X X X X X X H H H H",
    8:  "X X X X X X X X X X",
    9:  "X X X X X S X X S S",
    10: "S S S S S S S S S S",
    11: "X X X X X X X X X X" # cannot use the total value since two aces = two sixes
}

dealer_upcards = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11]

def make_strategy_table(rows):
    return {
        hand: dict(zip(dealer_upcards, actions.split()))
        for hand, actions in rows.items()
    }

# 1 deck S17 strategy tables
hard_1d_s17 = make_strategy_table(hard_1d_s17)
soft_1d_s17 = make_strategy_table(soft_1d_s17)
pair_1d_s17 = make_strategy_table(pair_1d_s17)

# 1 deck H17 strategy tables
hard_1d_h17 = make_strategy_table(hard_1d_h17)
soft_1d_h17 = make_strategy_table(soft_1d_h17)
pair_1d_h17 = make_strategy_table(pair_1d_h17)

# 6 deck S17 strategy tables
hard_6d_s17 = make_strategy_table(hard_6d_s17)
soft_6d_s17 = make_strategy_table(soft_6d_s17)
pair_6d_s17 = make_strategy_table(pair_6d_s17)

# 6 deck H17 strategy tables
hard_6d_h17 = make_strategy_table(hard_6d_h17)
soft_6d_h17 = make_strategy_table(soft_6d_h17)
pair_6d_h17 = make_strategy_table(pair_6d_h17)

def simple_optimal_strategy(hand, dealer_card1, can_split=True, can_double=True, hard_strategy=hard_1d_s17, soft_strategy=soft_1d_s17, pair_strategy=pair_1d_s17):
    
    # Determine which actions are available based on the hand
    if is_pair(hand):
        action = pair_strategy[hand_value([hand[0]])][hand_value([dealer_card1])]
        if action == "X" and can_split:
            return "X"  # If splitting is allowed, return the split action
    
    if is_soft(hand):
        action = soft_strategy[hand_value(hand)][hand_value([dealer_card1])]
    else:
        action = hard_strategy[hand_value(hand)][hand_value([dealer_card1])]

    # Check if the action is allowed based on the available options
    if action == "D" and not can_double:
        if is_soft(hand) and hand_value(hand) in [18, 19]:
            action = "S"
        else:
            action = "H"

    return(action)


# Optimal without double or split
# def optimal_without_double_or_split(hand, dealer_card1, can_split, can_double):
#     return(simple_optimal_strategy(hand, dealer_card1, can_split=False, can_double=False))

# def optimal_without_split(hand, dealer_card1, can_split, can_double):
#     return(simple_optimal_strategy(hand, dealer_card1, can_split=False, can_double=True))

# def optimal_without_double(hand, dealer_card1, can_split, can_double):
#     return(simple_optimal_strategy(hand, dealer_card1, can_split=True, can_double=False))


# Ignore dealer's upcard and just hit until x or bust

def hit_until_16_strategy(hand, dealer_card1, can_split, can_double):
    if hand_value(hand) < 16:
        return "H"
    else:
        return "S"

def hit_until_17_strategy(hand, dealer_card1, can_split, can_double):
    if hand_value(hand) < 17:
        return "H"
    else:
        return "S"

def hit_until_18_strategy(hand, dealer_card1, can_split, can_double):
    if hand_value(hand) < 18:
        return "H"
    else:
        return "S"

    
def generate_optimal_strategies(num_decks, hit_on_soft_17):
    # Create optimal strategies for given number of decks and hit on soft 17 rule
    if num_decks == 1 and hit_on_soft_17:
        def optimal_strategy(hand, dealer_card1, can_split, can_double):
            return simple_optimal_strategy(hand=hand, dealer_card1=dealer_card1, can_split=can_split, can_double=can_double, hard_strategy=hard_1d_h17, soft_strategy=soft_1d_h17, pair_strategy=pair_1d_h17)
    elif num_decks == 1 and not hit_on_soft_17:
        def optimal_strategy(hand, dealer_card1, can_split, can_double):
            return simple_optimal_strategy(hand=hand, dealer_card1=dealer_card1, can_split=can_split, can_double=can_double, hard_strategy=hard_1d_s17, soft_strategy=soft_1d_s17, pair_strategy=pair_1d_s17)
    elif num_decks == 6 and hit_on_soft_17:
        def optimal_strategy(hand, dealer_card1, can_split, can_double):
            return simple_optimal_strategy(hand=hand, dealer_card1=dealer_card1, can_split=can_split, can_double=can_double, hard_strategy=hard_6d_h17, soft_strategy=soft_6d_h17, pair_strategy=pair_6d_h17)
    elif num_decks == 6 and not hit_on_soft_17:
        def optimal_strategy(hand, dealer_card1, can_split, can_double):
            return simple_optimal_strategy(hand=hand, dealer_card1=dealer_card1, can_split=can_split, can_double=can_double, hard_strategy=hard_6d_s17, soft_strategy=soft_6d_s17, pair_strategy=pair_6d_s17)

    # Optimal without double or split
    def optimal_without_double_or_split(hand, dealer_card1, can_split, can_double):
        return(optimal_strategy(hand, dealer_card1, can_split=False, can_double=False))

    def optimal_without_split(hand, dealer_card1, can_split, can_double):
        return(optimal_strategy(hand, dealer_card1, can_split=False, can_double=True))

    def optimal_without_double(hand, dealer_card1, can_split, can_double):
        return(optimal_strategy(hand, dealer_card1, can_split=True, can_double=False))

    return(optimal_strategy, optimal_without_double, optimal_without_split, optimal_without_double_or_split)