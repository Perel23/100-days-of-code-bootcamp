# TODO-1: Ask the user for input
# TODO-2: Save data into dictionary {name: price}
# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary
import art
print(art.logo)

def find_winner(bidders):
    max_bidder = max(bidders, key=bidders.get)
    print(f"max bid is {bids[max_bidder]} of {max_bidder}")

bids = {}

while True:
    name = input("whats your name? ")
    bids[name] = int(input("whats your bid? "))
    go_on = input("are there any other bidders? ").lower()
    if go_on == "yes":
        print("\n" * 20)
    elif go_on == "no":
        find_winner(bids)
        break





