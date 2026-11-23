#!/usr/bin/env python3

def main():
    operation = input("Select your operation (Type help for help): ")
    match operation:
        case "+" | "-" | "/" | "*" | "**":
            print("")
        case "help":
            print("You must type in a valid operation, one of: +, -, /, *, **")
            return
        case _:
            print("Unknown answer!")
            return

    #
    #   Use float incase user wants to do partial numbers
    #

    num1 = float(input("Type the first number : "))
    num2 = float(input("Type the second number: "))

    match operation:
        case "+":
            print(f"{num1:.9g} + {num2:.9g} = {num1+num2:.9g}")
        case "-":
            print(f"{num1:.9g} - {num2:.9g} = {num1-num2:.9g}")
        case "/":
            print(f"{num1:.9g} / {num2:.9g} = {num1/num2:.9g}")
        case "*":
            print(f"{num1:.9g} * {num2:.9g} = {num1*num2:.9g}")
        case "**":
            print(f"{num1:.9g} ** {num2:.9g} = {num1**num2:.9g}")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        import sys
        sys.exit(1)
