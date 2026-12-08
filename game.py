import numpy as np

from cards import card_name, draw_card, hand_value, is_pair, create_deck, is_soft

def play_hand(deck, hand, dealer_card1, bet_amount, strategy, available_balance, allow_negative = True, verbose = True, split_aces = False, splits_remaining = 3):
    action = ""

    # If the hand is a split aces hand, we automatically stand after drawing one card
    if split_aces:
        if verbose:
            print(f"Split Ace hand stands with a value of {hand_value(hand)}.")
        return deck, [hand], [bet_amount], available_balance, splits_remaining
    
    while hand_value(hand) < 21 and action not in ["S", "D", "X"]:
        if verbose: print("===================================")

        # Determine which actions are available based on the hand
        if len(hand) == 2 and is_pair(hand) and (allow_negative or bet_amount <= available_balance) and splits_remaining > 0:
            can_split = True
        else:
            can_split = False

        if len(hand) == 2 and (allow_negative or bet_amount <= available_balance):
            can_double = True
        else:
            can_double = False

        # Choose action based
        action = strategy(hand, dealer_card1, can_split, can_double)

        # This is a failsafe but can lowkey delete
        if action == "D" and not can_double:
            action = "H"  # If doubling down is not allowed due to insufficient funds, default to hitting
        if action == "X" and not can_split:
            action = "H"  # If splitting is not allowed due to insufficient funds, default to hitting

        # Perform action
        if action == "H":
            card, deck = draw_card(deck)
            hand.append(card)
            if verbose: print(f"You drew: {card_name(card)}.")
            if verbose: print(f"Your hand value is: {hand_value(hand)}.")
        elif action == "S":
            if verbose: print(f"You stand with a hand value of {hand_value(hand)}.")
        elif action == "D":
            if len(hand) == 2 and (allow_negative or bet_amount <= available_balance):
                available_balance -= bet_amount
                bet_amount *= 2 
                card, deck = draw_card(deck)
                hand.append(card)
                if verbose: print(f"You doubled down and drew: {card_name(card)}.")
                if verbose: print(f"Your hand value is: {hand_value(hand)}.")
            else:
                if verbose: print("You can only double down on your first move with sufficient funds.")
                #action = ""
        elif action == "X":
            if len(hand) == 2 and is_pair(hand) and (allow_negative or bet_amount <= available_balance) and splits_remaining > 0:
                available_balance -= bet_amount  # Deduct the bet amount for the split hand

                # Check if we are splitting aces
                split_aces = hand[0] % 13 == 1
                splits_remaining -= 1  # Decrease the number of splits remaining
                
                # Split the hand into two hands
                if verbose: print("===================================")
                split_card1, deck = draw_card(deck)
                if verbose: print(f"Now playing the split hand: {card_name(hand[0])}.")
                if verbose: print(f"You drew: {card_name(split_card1)}.")
                if verbose: print(f"Split Hand: {card_name(hand[0])} {card_name(split_card1)}")
                deck, hand1, bet_amount1, available_balance, splits_remaining = play_hand(deck, [hand[0], split_card1], dealer_card1, bet_amount, strategy, available_balance, allow_negative, verbose, split_aces, splits_remaining)

                if verbose: print("===================================")
                if verbose: print(f"Now playing the split hand: {card_name(hand[1])}.")
                split_card2, deck = draw_card(deck)
                if verbose: print(f"You drew: {card_name(split_card2)}.")
                if verbose: print(f"Split Hand: {card_name(hand[1])} {card_name(split_card2)}")
                deck, hand2, bet_amount2, available_balance, splits_remaining = play_hand(deck, [hand[1], split_card2], dealer_card1, bet_amount, strategy, available_balance, allow_negative, verbose, split_aces, splits_remaining)
                
                # Combine the two hands into one for the dealer to play against
                hands = hand1 + hand2 # + joins the lists of lists
                bet_amounts = bet_amount1 + bet_amount2
            else: 
                if verbose: print("You can only split if you have a pair and sufficient funds.")
                action = ""
        else:
            if len(hand) == 2 and (allow_negative or bet_amount <= available_balance):
                if is_pair(hand):
                    if verbose: print("Invalid input. Please enter H, S, D, or X.")
                else:
                    if verbose: print("Invalid input. Please enter H, S, or D.")
            else:
                if verbose: print("Invalid input. Please enter H or S.")
    
    if action == "X":
        return deck, hands, bet_amounts, available_balance, splits_remaining
    else:
        return  deck, [hand], [bet_amount], available_balance, splits_remaining

def apply_results(result, player_balance, bet_amount, verbose = True):
    if result == "win":
        player_balance += bet_amount
        if verbose: print(f"You won ${bet_amount}. Your new balance is ${player_balance}.")
    elif result == "blackjack":
        player_balance += bet_amount * 1.5
        if verbose: print(f"You got a blackjack! You won ${int(bet_amount * 1.5)}. Your new balance is ${player_balance}.")
    elif result == "lose":
        player_balance -= bet_amount
        if verbose: print(f"You lost ${bet_amount}. Your new balance is ${player_balance}.")
    elif result == "tie":
        if verbose: print(f"It's a tie! Your balance remains ${player_balance}.")
    return player_balance

#Main blackjack game
def blackjack_game(player_balance, bet_amount, strategy, allow_negative = True, verbose = True, num_decks = 1, hit_on_soft_17 = False):
    
    deck = create_deck(num_decks)

    player_card1, deck = draw_card(deck)
    player_card2, deck = draw_card(deck)

    hand = [player_card1, player_card2]
    
    # Vectoise to handle split hands
    bet_amounts = [bet_amount]
    hands = [hand]

    dealer_card1, deck = draw_card(deck)
    dealer_card2, deck = draw_card(deck)

    dealer_hand = [dealer_card1, dealer_card2]

    if verbose: print(f"Your cards are: {card_name(player_card1)} and {card_name(player_card2)}.")
    if verbose: print(f"Dealer's cards are: {card_name(dealer_card1)} and ???.")
    if verbose: print(f"Your hand value is: {hand_value(hand)}.")

    available_balance = player_balance - bet_amount  # Calculate available balance after placing the initial bet

    # Check for blackjack for player
    if hand_value(hand) == 21:
        # Player has blackjack
        if verbose: print("You got a blackjack! Let's see what the dealer has...")
        # If blackjack, dealer reveals their cards
        if verbose: print(f"Dealer's cards are: {card_name(dealer_card1)} and {card_name(dealer_card2)}.")
        if hand_value(dealer_hand) == 21:
            if verbose: print("Dealer also has a blackjack! It's a tie.")
            result = ["tie"]
        else:
            if verbose: print("Dealer does not have a blackjack. You win!")
            result = ["blackjack"]
    else:
        # Check if the dealer has blackjack (peak version of poker rules))
        if hand_value(dealer_hand) == 21:
            if verbose: print(f"Dealer's cards are: {card_name(dealer_card1)} and {card_name(dealer_card2)}.")
            if verbose: print(f"Dealer has a blackjack. Dealer wins.")
            result = ["lose"]
        else:
            # Player does not have blackjack, so their turn to draw until they bust or stand
            deck, hands, bet_amounts, available_balance, splits_remaining = play_hand(deck, hand, dealer_card1, bet_amount, strategy, available_balance, allow_negative, verbose)

            result = [""] * len(hands)  # Initialize result list for each hand

        # Check if player i resulted in a split hand
        all_busted = True
        for i in range(len(hands)):
            if hand_value(hands[i]) > 21:
                if verbose: print(f"You busted with a hand value of {hand_value(hands[i])}. Dealer wins.")
                result[i] = "lose"
            else:
                all_busted = False

        # Neither has blackjack, and player has not busted, so dealer's turn to draw until they reach 17 or higher
        if not all_busted:    
            if verbose: print(f"Dealer's cards are: {card_name(dealer_card1)} and {card_name(dealer_card2)}.")
            # Assuming that dealer does not hit on soft 17
            while hand_value(dealer_hand) < 17 or (hand_value(dealer_hand) == 17 and hit_on_soft_17 and is_soft(dealer_hand)):
                dealer_card, deck = draw_card(deck)
                dealer_hand.append(dealer_card)
                if verbose: print(f"Dealer drew: {card_name(dealer_card)}.")
                if verbose: print(f"Dealer's hand value is: {hand_value(dealer_hand)}.")

            # Check if dealer busted
            if hand_value(dealer_hand) > 21:
                if verbose: print(f"Dealer busted with a hand value of {hand_value(dealer_hand)}. You win.")
                for i in range(len(hands)):  
                    if hand_value(hands[i]) <= 21:
                        result[i] = "win"
            else:
                for i in range(len(hands)):
                    # Filter out hands that have already busted
                    if hand_value(hands[i]) <= 21:
                        # Neither has busted, so compare hand values
                        if hand_value(hands[i]) > hand_value(dealer_hand):
                            if verbose: print(f"You win with a hand value of {hand_value(hands[i])} against the dealer's {hand_value(dealer_hand)}.")
                            result[i] = "win"
                        elif hand_value(hands[i]) < hand_value(dealer_hand):
                            if verbose: print(f"Dealer wins with a hand value of {hand_value(dealer_hand)} against your {hand_value(hands[i])}.")
                            result[i] = "lose"
                        else:
                            if verbose: print(f"It's a tie with both having a hand value of {hand_value(hands[i])}.")
                            result[i] = "tie"

    
    
    return(result, player_balance, bet_amounts)


