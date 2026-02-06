MENU = {
    "espresso": {"ingredients": {"water": 50, "coffee": 18}, "cost": 1.5},
    "latte":    {"ingredients": {"water": 200, "milk": 150, "coffee": 24}, "cost": 2.5},
    "cappuccino":{"ingredients": {"water": 250, "milk": 100, "coffee": 24}, "cost": 3.0},
}

resources = {
    "ingredients": {"water": 300, "milk": 200, "coffee": 100},
    "money": 0.0
}

def print_resources():
    for item, value in resources["ingredients"].items():
        unit = "ml" if item in ("water", "milk") else "g"
        print(f"{item.capitalize()}: {value}{unit}")
    print(f"Money: ${resources['money']:.2f}")

def calculate_sum(quarters, dimes, nickels, pennies):
    return round(0.25*quarters + 0.10*dimes + 0.05*nickels + 0.01*pennies, 2)

def make_coffee():
    while True:
        choice = input("What would you like? (espresso/latte/cappuccino): ").lower().strip()

        # off/report/invalid
        if choice == "off":
            return
        if choice == "report":
            print_resources()
            continue
        if choice not in MENU:
            print("Sorry, I don't have that drink. Try espresso/latte/cappuccino.")
            continue

        whats_needed = MENU[choice]["ingredients"]

        # check ingredients
        for ingredient, need in whats_needed.items():
            have = resources["ingredients"].get(ingredient, 0)
            if need > have:
                print(f"Sorry there is not enough {ingredient}.")
                break
        else:
            # get coins
            try:
                quarters = int(input("how many quarters: "))
                dimes    = int(input("how many dimes: "))
                nickels  = int(input("how many nickels: "))
                pennies  = int(input("how many pennies: "))
            except ValueError:
                print("Please enter whole numbers for coins.")
                continue

            coin_sum = calculate_sum(quarters, dimes, nickels, pennies)
            amount_needed = MENU[choice]["cost"]

            if coin_sum < amount_needed:
                print("Sorry that's not enough money. Money refunded.")
                continue

            change = round(coin_sum - amount_needed, 2)
            if change > 0:
                print(f"Here is ${change:.2f} in change.")

            # update resources (only subtract what’s needed)
            for ingredient, need in whats_needed.items():
                resources["ingredients"][ingredient] -= need
            resources["money"] = round(resources["money"] + amount_needed, 2)

            print(f"Making your {choice}... ☕️ Enjoy!\n")

# run
make_coffee()
