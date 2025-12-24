from art import logo
print(logo)

import random

users_hand = []
dealers_hand = []
current_user_score = 0
current_dealer_score = 0
new_score = 0
cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]


def add_cards(n1, n2):
    """Adds the value of two cards"""
    return n1 + n2



def draw_card(hand):
    """Returns random card from the deck and adds it to the respective hand of the user or house"""
    card_value = random.choice(cards)
    hand.append(card_value)
    return card_value



def calculate_score(hand):
    """Calculates the score of the user or house"""
    score = sum(hand)
    # Turn Aces (11) into 1 until we stop busting or run out of Aces
    while score > 21 and 11 in hand:
        hand[hand.index(11)] = 1
        score = sum(hand)
    return score



def hit(which_hand, which_current_score):
    """Actions taken when the user decides to hit"""
    draw_card(hand=which_hand)
    which_current_score = calculate_score(which_hand)
    print(f"\nYour new hand is {which_hand} and new score is {which_current_score}.")

    while which_current_score < 21:
        again = input("Hit again? 'h' for hit or 's' for stay: ").lower()
        if again == 'h':
            draw_card(hand=which_hand)
            which_current_score = calculate_score(which_hand)
            print(f"\nYour new hand is {which_hand} and new score is {which_current_score}.")
        elif again == 's':
            break

    return which_current_score



def stay(which_hand, stay_dealer_score):
    """Actions taken when user decides to stay"""
    stay_dealer_score = calculate_score(which_hand)

    while stay_dealer_score < 17:
        draw_card(hand=which_hand)
        stay_dealer_score = calculate_score(which_hand)

    print(f"The new dealer hand is {which_hand} and new house score is {stay_dealer_score}")
    return stay_dealer_score



def game_rules(user_score, dealer_score, users_hand, dealers_hand):
    """Defines the rules of the game and actions to take in different scenarios"""
    if user_score > 21:
        print(f'\nYOU BUST - YOU LOSE! Your hand is {users_hand} and score is {user_score}. ')
    elif user_score == 21 and dealer_score != 21:
        print(f'\nBLACK JACK - YOU WIN! Your hand is {users_hand} and score is {user_score}. '
              f'\nThe dealer\'s hand is {dealers_hand} and score is {dealer_score}. ')
    elif dealer_score == 21 and user_score < 21:
        print(f'\nYOU LOSE! Your hand is {users_hand} and score is {user_score}. '
              f'\nThe dealer\'s hand is {dealers_hand} and score is {dealer_score}. ')
    elif dealer_score > user_score and dealer_score <= 21:
        print(f'\nYOU LOSE! Your hand is {users_hand} and score is {user_score}. '
              f'\nThe dealer\'s hand is {dealers_hand} and score is {dealer_score}. ')
    elif user_score == dealer_score:
        print(f'\nDRAW! Your hand is {users_hand} and score is {user_score}. '
              f'\nThe dealer\'s hand is {dealers_hand} and score is {dealer_score}. ')
    elif user_score > dealer_score and user_score < 21:
        print(f'\nYOU WIN! Your hand is {users_hand} and score is {user_score}. '
              f'\nThe dealer\'s hand is {dealers_hand} and score is {dealer_score}. ')
    elif dealer_score > 21:
        print(f'\nDEALER BUST - YOU WIN! Your hand is {users_hand} and score is {user_score}. '
              f'\nThe dealer\'s hand is {dealers_hand} and score is {dealer_score}. ')



def play_black_jack():
    play = True
    while play:
        want_to_play = input("\nDo you want to play a game of Black Jack? Type 'y' for Yes and 'n' for No: ").lower()
        if want_to_play == "y":
            users_hand.clear()
            dealers_hand.clear()
            current_user_score = 0
            current_dealer_score = 0

            user_card1 = draw_card(hand= users_hand)
            user_card2 = draw_card(hand= users_hand)
            dealer_card1 = draw_card(hand= dealers_hand)
            dealer_card2 = draw_card(hand= dealers_hand)


            current_user_score = calculate_score(users_hand)
            current_dealer_score = calculate_score(dealers_hand)


            print(f"Your cards: {users_hand}, current score: {current_user_score}")
            print(f"House's first card: {dealers_hand[0]}")


            hit_or_stay = input("Would you like to hit 'h' or stay 's'?: ").lower()
            if hit_or_stay == "h":
                current_user_score = hit(which_hand = users_hand, which_current_score = current_user_score)
                current_dealer_score = stay(which_hand = dealers_hand, stay_dealer_score = current_dealer_score)
                game_rules(current_user_score, current_dealer_score, users_hand, dealers_hand)


            elif hit_or_stay == "s":
                current_dealer_score = stay(which_hand = dealers_hand, stay_dealer_score = current_dealer_score)
                game_rules(current_user_score, current_dealer_score, users_hand, dealers_hand)


        elif want_to_play == "n":
            print('Thank you! Have a great day')
            play = False


play_black_jack()


