import random
import os

logo = r'''
.------.            _     _            _    _            _      
|A_  _ |.          | |   | |          | |  (_)          | |     
|( \/ ).-----.     | |__ | | __ _  ___| | ___  __ _  ___| | __  
| \  /|K /\  |     | '_ \| |/ _' |/ __| |/ / |/ _' |/ __| |/ /  
|  \/ | /  \ |     | |_) | | (_| | (__|   <| | (_| | (__|   <   
'-----| \  / |     |_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_\  
      |  \/ K|                            _/ |                  
      '------'                           |__/                   
'''

def clear():
    os.system("cls")

def deal_card():
    cards = [11, 10]
    card = random.choice(cards)
    return card

def calculate_score(cards):
    if sum(cards) == 21 and len(cards) == 2:
        return 0
    
    while 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)
    return sum(cards)

def compare(user_score, computer_score):
    if user_score == computer_score:
        return "Draw."
    elif user_score == 0:
        return "You win with a Blackjack!"
    elif computer_score == 0:
        return "You lose, opponent has a Blackjack!"
    elif user_score > 21:
        return "You went over, you lose!"
    elif computer_score > 21:
        return "You win. Opponent went over!"
    elif user_score > computer_score:
        return "You win."
    else:
        return "You lose."

def play_game():
    user_cards = []
    user_score = -1
    computer_cards = []
    computer_score = -1
    is_game_over = False

    for _ in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())

        # ##################################
        # # This creates an error
        # new_card = deal_card()
        # user_cards.extend(new_card)
        # # or
        # user_cards += new_card
        # # To fix this
        # new_card = [deal_card()]
        # ##################################

    while not is_game_over:
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)
        print(f"Your cards: {user_cards}, current score: {user_score}")
        print(f"Computer's first card: {computer_cards[0]}")

        ###############################################################################################
        # # This is teacher version. This approach contradicts the rule of a real game.               #
        # if user_score == 0 or computer_score == 0 or user_score > 21:                               #
        #     is_game_over = True                                                                     #
        # else:                                                                                       #
        #     user_should_deal = input("Type 'y' to get another card, type 'n' to pass: ").lower()    #
        #     if user_should_deal == 'y':                                                             #
        #         user_cards.append(deal_card())                                                      #
        #     else:                                                                                   #
        #         is_game_over = True                                                                 #
        ###############################################################################################

        # This is my version.
        # The dealer card is hidden, in a real game at this moment,
        # no one can tell if the dealer has a blackjack.
        if user_score == 0 or user_score > 21:
            is_game_over = True
        else:
            if input("Type 'y' to get another card, type 'n' to pass: ").lower() == 'y':
                user_cards.append(deal_card())
            else:
                is_game_over = True
        ###############################################################################################

    ###########################################################################################################
    # # This is teacher version. This approach contradicts the rule of a real game.                           #
    # while computer_score != 0 and (computer_score < 17 or (computer_score == 17 and 11 in computer_cards)): #
    #     computer_cards.append(deal_card())                                                                  #
    #     computer_score = calculate_score(computer_cards)                                                    #
    #                                                                                                         #
    # print(f"Your final hand: {user_cards}, final score: {user_score}")                                      #
    # print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")                        #
    # print(compare(user_score=user_score, computer_score=computer_score))                                    #
    ###########################################################################################################

    # This is my version.
    # If the player is bust, he/she loses immediately regardless of the dealer's hand.
    # Another update is that, when one has Blackjack, the program will print BLACKJACK instead of the 0 score.
    if user_score > 21:
        print(f"Your final hand: {user_cards}, final score: {user_score}")
        print(compare(user_score=user_score, computer_score=computer_score))
    else:
        while computer_score != 0 and (computer_score < 17 or (computer_score == 17 and 11 in computer_cards)):
            computer_cards.append(deal_card())
            computer_score = calculate_score(computer_cards)
        if user_score == 0 and computer_score == 0:
            print(f"Your final hand: BLACKJACK.")
            print(f"Computer's final hand: BLACKJACK.")
        elif computer_score == 0:
            print(f"Your final hand: {user_cards}, final score: {user_score}")
            print(f"Computer's final hand: BLACKJACK.")
        elif user_score == 0:
            print(f"Your final hand: BLACKJACK.")
            print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")
        else:
            print(f"Your final hand: {user_cards}, final score: {user_score}")
            print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")
        print(compare(user_score=user_score, computer_score=computer_score))
    ###########################################################################################################


while input("Do you want to play a game of Blackjack? Type 'y' or 'n': ").lower() == 'y':
    clear()
    print(logo)
    play_game()







