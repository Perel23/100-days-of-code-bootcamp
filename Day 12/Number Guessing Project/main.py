import random

print("welcome to guess the number")
print("im thinking of a number betweeen 1-100, try to guess")
diff = input("type 'easy'/ 'hard' for difficulty: ").lower()
guesses = 10 if diff == 'easy' else 5

def pick_a_random():
    return random.randint(1, 100)

target = pick_a_random()
for i in range(0,guesses):
    inp = int(input(f"you have {guesses} left \nur guess: "))

    if inp < target:

        print("too low, try again")
    elif inp > target:
        print("too high, try again")
    else:
        print(f"got it nigga, the answer is {target}")
        break
    guesses -= 1

print("refresh to run again")