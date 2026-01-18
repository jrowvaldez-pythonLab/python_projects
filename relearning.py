import random

print("""
██████╗ ██╗      █████╗  ██████╗██╗  ██╗     ██╗ █████╗  ██████╗██╗  ██╗  
██╔══██╗██║     ██╔══██╗██╔════╝██║ ██╔╝     ██║██╔══██╗██╔════╝██║ ██╔╝
██████╔╝██║     ███████║██║     █████╔╝      ██║███████║██║     █████╔╝ 
██╔══██╗██║     ██╔══██║██║     ██╔═██╗ ██   ██║██╔══██║██║     ██╔═██╗ 
██████╔╝███████╗██║  ██║╚██████╗██║  ██╗╚█████╔╝██║  ██║╚██████╗██║  ██╗
╚═════╝ ╚══════╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝ ╚════╝ ╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝ 
""")


def user_cards(card_list, player_cards):
    """To provide 2 random cards to user"""
    new_card = random.choices(card_list)
    player_cards.extend(new_card)
    return player_cards


def player_score_tracker(player_deck):
    """To track player score"""
    score = 0
    for i in player_deck:
        score += int(i)
    return score


def computer_cards(card_list, dealer_cards):
    """To provide 2 random cards to user"""
    new_card = random.choices(card_list)
    dealer_cards.extend(new_card)
    return dealer_cards


def computer_score_tracker(player_deck):
    """To track computer score"""
    score = 0
    for i in player_deck:
        score += int(i)
    return score


def blackjack_game():
    """"For rule and sequence of the game "Blackjack"""
    deck = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14"]
    player_deck = []
    computer_deck = []

    player_cards = user_cards(deck, player_deck)
    player_cards = user_cards(deck, player_deck)
    player_score = player_score_tracker(player_cards)
    print(f"Your cards: {player_cards}, current score: {player_score}")

    computer_card = computer_cards(deck, computer_deck)
    computer_card = computer_cards(deck, computer_deck)
    computer_score = computer_score_tracker(computer_card)
    print(f"Computer cards: {computer_card}, current score: {computer_score}")





blackjack_game()