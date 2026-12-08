import numpy as np
import random

# Define card functions
def card_name(index):    
    # Suit
    if index < 14:
        suit = "\u2660" # ♠
    elif index < 27:
        suit = "\u2666" # ♦
    elif index < 40:
        suit = "\u2663" # ♣
    else:
        suit = "\u2665" # ♥

    # Rank
    if index%13 == 1:
        rank =  "A"
    elif index%13 == 2:
        rank = "2"
    elif index%13 == 3:
        rank = "3"
    elif index%13 == 4:
        rank = "4"
    elif index%13 == 5:
        rank = "5"
    elif index%13 == 6:
        rank = "6"
    elif index%13 == 7:
        rank = "7"
    elif index%13 == 8:
        rank = "8"
    elif index%13 == 9:
        rank = "9"
    elif index%13 == 10:
        rank = "10"
    elif index%13 == 11:
        rank = "J"
    elif index%13 == 12:
        rank = "Q"
    else:
        rank = "K"

    return rank + suit

def deck_print(deck):
    print(f"Remaining deck is:")
    for i in range(len(deck)):
        print(f"{card_name(deck[i])} ", end="")
        
def draw_card(deck):
    number = random.randint(1, len(deck))
    card = deck[number - 1]
    deck = np.delete(deck, number-1)
    return card, deck

def hand_value(hand):
    value = 0
    aces = 0
    for card in hand:
        if card%13 == 1:
            value += 11
            aces += 1
        elif card%13 >= 10:
            value += 10
        elif card%13 == 0:
            value += 10
        else:
            value += card%13
    # Adjust for aces if the value is over 21
    while value > 21 and aces > 0:
        value -= 10
        aces -= 1
    return value

def is_pair(hand):
    if len(hand) == 2 and hand[0]%13 == hand[1]%13:
        return True
    else:
        return False

def is_soft(hand):
    value = 0
    aces = 0
    for card in hand:
        if card%13 == 1:
            value += 11
            aces += 1
        elif card%13 >= 10:
            value += 10
        elif card%13 == 0:
            value += 10
        else:
            value += card%13
    # Adjust for aces if the value is over 21
    while value > 21 and aces > 0:
        value -= 10
        aces -= 1

    if aces > 0:
        return True
    else:
        return False 

def create_deck(num_decks=1):
    deck = np.tile(np.arange(1, 53), num_decks)
    return deck