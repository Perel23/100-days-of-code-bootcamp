#print the first logo-> option a-> logo 2 -> option b
#write a function that prints a player (function)
#validate answer (function)
#keep count of score\
#switch player b to be a
#pick a random player for b (function)
#flow: picking 2 random players-> enter game loop-> printing shit-> getting input-> claculating answer->
#go on/ stop game and show final score

from game_data import data
import art
import random

def pick_player(exclude = None):
    while True:
        player = random.choice(data)
        if exclude is None or player != exclude:
            return player

def print_player(entry):
    return f"{entry['name']}, {entry['description']} from {entry['country']}"

def calculate_ans(picked, other):
    return True if picked["follower_count"] > other["follower_count"] else False

def game(a,b,score):

    print(art.logo)
    print(f"player A: {print_player(a)}")
    print(art.vs)
    print(f"player B: {print_player(b)}")
    choice = input("Who has more followers A or B? ").lower()
    while choice not in ("a", "b"):
        choice = input("invalid, try again").lower()
    if choice == 'a':
        ans = calculate_ans(a, b)
    else:
        ans = calculate_ans(b,a)
    if ans:
        a = b
        b = pick_player()
        score += 1
        print(f"Correct! Score: {score}")
        return game(a,b, score)
    else:
        return score

player_a = pick_player()
player_b = pick_player(exclude = player_a)

#fix that player b won't be the same as a

res = game(player_a, player_b, 0)
print(f"Wrong :(\nScore: {res}")



