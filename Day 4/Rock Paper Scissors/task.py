import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

hands = [rock, paper, scissors]
users_input = int(input("pls choose rock, papper, scissors- 0, 1, 2"))
if users_input > 2:
    print("Gay")
    exit(0)

print("Yours choice")
print(hands[users_input])

computer_choice = random.randint(0, 2)
print("Computers choice")
print(hands[computer_choice])

if users_input == computer_choice:
    print("Draw")
elif (users_input +2) % 3 == computer_choice:
    print("Won")
else:
    print("Loser")
