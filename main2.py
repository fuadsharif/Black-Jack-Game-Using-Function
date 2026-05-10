import random
import art
def deal_cards():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    card = random.choice(cards)
    return card

def calculate_score(cards):
    score= sum(cards)

    if score==21 and len(cards)==2:
        return 0 #0 represents blackjack in our game

    if 11 in cards and score>21:
        cards.remove(11)
        cards.append(1)

    return score

def compare_score(u_score,c_score):
    if u_score == c_score:
        return "Draw"
    elif c_score == 0:
        return "Lose, opponent has Blackjack"
    elif u_score == 0:
        return "Win with a Blackjack"
    elif u_score > 21:
        return "You went over. You lose"
    elif c_score > 21:
        return "Opponent went over. You win"
    elif u_score > c_score:
        return "You win"
    else:
        return "You lose"

def play_game():
    print(art.logo)
    user_cards = []
    computer_cards = []
    computer_score = -1
    user_score = -1
    for card in range(2):
        user_cards.append(deal_cards())
        computer_cards.append(deal_cards())

    game_over=False

    while not game_over:
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)
        print(f"User cards: {user_cards}, user score: {user_score}")
        print(f"Computer first card: {computer_cards[0]}")

        if user_score == 0 or computer_score == 0 or user_score > 21:
            game_over = True

        else:
            card_choice = input("Type 'y' to get another card or type 'n' to pass: ")
            if card_choice == "y":
                user_cards.append(deal_cards())
                user_score = calculate_score(user_cards)
            elif card_choice == "n":
                game_over=True


    while computer_score!=0 and computer_score<17:
        computer_cards.append(deal_cards())
        computer_score = calculate_score(computer_cards)
    print(f"Your final hand: {user_cards}, final score: {user_score}")
    print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")
    print(compare_score(user_score,computer_score))

while input("Do you want to play a game of Blackjack? Type 'y' or 'n': ") == "y":
    print("\n" * 20)
    play_game()



