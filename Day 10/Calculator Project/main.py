import art

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

operations = {
    "+" : add,
    "-" : subtract,
    "*" : multiply,
    "/" : divide,
}

def calc():
    print(art.logo)
    n1 = int(input("enter a num: "))

    while True:
        oper = input("enter an operation: ")
        n2 = int(input("enter a second num: "))
        res = operations[oper](n1,n2)
        print(res)
        go_on = input("go on? 'y' or 'n': ").lower()
        if go_on == 'y':
            n1 = res
        elif go_on == 'n':
            print('\n' *20)
            calc()


calc()