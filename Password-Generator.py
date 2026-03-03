import random

def get_pwd_len():
    return int(input("Enter desired password length: "))

def gen_pwd(length, upper, lower, numbers, symbols):
    password = ""
    character = ""
    choices = ["upper", "lower", "number", "symbol"]
    for i in range(length):
        choice = random.choice(choices)
        if choice == "upper":
            character = random.choice(upper)
            password = password + character
        if choice == "lower":
            character = random.choice(lower)
            password = password + character
        if choice == "number":
            character = random.choice(numbers)
            password = password + character
        if choice == "symbol":
            character = random.choice(symbols)
            password = password + character

    return password


def validate_password(length, password, upper, lower, numbers, symbols):
    while True:
        has_upper = False
        has_lower = False
        has_number = False
        has_symbol = False

        for character in password:
            if character in upper:
                has_upper = True
            if character in lower:
                has_lower = True
            if character in numbers:
                has_number = True
            if character in symbols:
                has_symbol = True
        
        if has_upper and has_lower and has_number and has_symbol:
            return password
        else:
            password = gen_pwd(length, upper, lower, numbers, symbols)

def main():
    upper = ["A","B","C","D","E","F"]
    lower = ["a","b","c","d","e","f"]
    numbers = ["0", "1", "2", "3","4","5","6","7","8","9"]
    symbols = ["!","@","#","$","%","&"]
    length = get_pwd_len()
    password = gen_pwd(length, upper, lower, numbers, symbols)
    password = validate_password(length, password, upper, lower, numbers, symbols)
    print(password)

main()
