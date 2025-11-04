import random, sys

print('Welcome to roulete! Place your bets')
print("type 'quit' at anytime to exit")

GREEN = {'0', '00'}
BLACK = {'2', '4', '6', '8', '10', '11', '13', '15', '17', '20', '22',
         '24', '26', '28', '29', '31', '33', '35'}
RED = {'1', '3', '5', '7', '9', '12', '14', '16', '18', '19', '21',
       '23', '25', '27', '30', '32', '34', '36'}

POCKETS = []
POCKETS.extend(GREEN)
POCKETS.extend(RED)
POCKETS.extend(BLACK)

def quit_check(value: str):
    if value.lower() == "quit":
        print("Goodbye!")
        sys.exit()



def pocket_color(pocket: str) -> str:
    if pocket in GREEN:
        return "green"
    if pocket in RED:
        return "red"
    if pocket in BLACK:
        return "black"
    return "unknown"


def get_bets():
    while True:
        kind = input('Choose a bet type; (Color or Number): ').strip().lower()
        quit_check(kind)
        if kind in ("color", "number"):
            break
        print("invalid type, enter 'color' or 'number' (or 'quit')")

    if kind == "color":
        while True:
            choice = input('choose color: red, black, or green: ').strip().lower()
            quit_check(choice)
            if choice in ("red", "black", "green"):
                break
            print("invalid color, try again")
    else:
        valid_numbers = {'0', '00'} | {str(i) for i in range(1, 37)}
        while True:
            choice = input('choose a number; 0, 00, or any number 1-36: ').strip().lower()
            quit_check(choice)
            if choice in valid_numbers:
                break
            print("invalid number, try again")

    while True:
        amount = input("enter bet amount: $").strip().lower()
        quit_check(amount)
        try:
            amount = float(amount)
            if amount > 0:
                break
            print("enter a positive amount")
        except ValueError:
            print("enter a number")

    return kind, choice, amount


def spin_wheel() -> str:
    return random.choice(POCKETS)

while True:
    bet_type, bet_choice, bet_amount = get_bets()
    result = spin_wheel()
    result_color = pocket_color(result)
    print('\n--- Spin Result ---')
    print('The ball landed on:', result, f"({result_color})")
#.2f is a cool way to show money in python, it formats numbers as a fixed float with 2 digits after a decimal.
    if bet_type == "color":
        if result_color == bet_choice:
            winnings = bet_amount * 2
            print(f"You won! \nYou won ${winnings:.2f}")
        else:
            winnings = -bet_amount
            print("You lost!")
    elif bet_type == "number":
        if result == bet_choice:
            winnings = bet_amount * 35
            print(f"You won! \nYou won ${winnings:.2f}")
        else:
            winnings = -bet_amount
            print("You lost!")


    print(f"Net result: ${winnings:.2f}")
    again = input("\nPlay again? (yes/no): ").strip().lower()
    quit_check(again)
    if again not in ("yes", "y", "ye", "one more spin"):
        print("Goodbye!")
        break