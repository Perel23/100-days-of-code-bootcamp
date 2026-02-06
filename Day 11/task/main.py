import random
import sys

cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]


def deal_cards():
    l1 = random.choices(cards, k=2)
    l2 = random.choices(cards, k=2)
    return l1, l2

def adjust_ace(cards_list, curr_sum):
    if curr_sum > 21 and 11 in cards_list:
        ace_index = cards_list.index(11)
        cards_list[ace_index] = 1
    return sum(cards_list)

#def hit_or_stand(cards):

def print_cards(user_cards, computer_cards, user_score):
    print(f"ur cards {user_cards}, current score: {user_score}")
    print(f"computer's first card: {computer_cards[0]}")

def win():
    print("you win")
    print(f"{user_cards}")
    print(f"{computer_cards}")


def lose():
    print("you lose")
    print(f"{user_cards}")
    print(f"{computer_cards}")


def draw():
    print("it's a draw")  # <<< keep output clean

# -------------------------------
# <<< NEW: generic hit loop >>>
def play_hits(hand, score, decider, after_draw=None):
    """
    Keep taking cards while decider(hand, score) returns True.
    - hand: the current list of cards (mutated in-place)
    - score: current sum (int)
    - decider: function (hand, score) -> bool
    - after_draw: optional callback to run after each draw (e.g., print)
    Returns: final score (int)
    """
    want_card = True
    while want_card and score <= 21:
        want_card = decider(hand, score)
        if want_card:
            new_card = random.choice(cards)
            hand.append(new_card)
            score = adjust_ace(hand, score)
            if after_draw:
                after_draw()
    return score

# <<< Two tiny deciders >>>
def user_should_hit(hand, score):
    choice = input("want new card? 'y' / 'n': ").strip().lower()
    return choice == 'y'

def computer_should_hit(hand, score):
    return random.choice([True, False])
# -------------------------------


while True:
    wanna_play = input("wanna play blackjack? 'y' / 'n': ")
    if wanna_play:
        computer_cards, user_cards = deal_cards()
        user_score = sum(user_cards)
        print_cards(user_cards, computer_cards, user_score)

        # <<< USER TURN using the generic function
        user_score = play_hits(
            user_cards,
            user_score,
            user_should_hit,
            after_draw=lambda: print_cards(user_cards, computer_cards, user_score)  # prints like your loop
        )

        if user_score == 21:
            win()
            print("black jack babyyy")
            continue
        elif user_score > 21:
            lose()
            print("u went over bruh")
            continue

        # <<< COMPUTER TURN using the same function
        computer_score = sum(computer_cards)
        computer_score = play_hits(computer_cards, computer_score, computer_should_hit)

        if computer_score == 21:
            win()
            print("you got blacked jacked baby")
            continue
        elif computer_score > 21:
            win()
            print("the computer went over")
            continue
        elif user_score == computer_score:
            draw()
            print("draw!")
            continue
