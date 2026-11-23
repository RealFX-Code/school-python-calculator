#!/usr/bin/env python3

def do_percentage():
    num1 = float(input("Base number               : "))
    num2 = float(input("Percentage of base number : "))
    percent = (num1 / 100) * num2
    print(f"{num2:.9g}% of {num2:.9g} is {percent:.9g}")

def main():
    shouldContinue = True
    while shouldContinue:
        operation = input("Select your operation (Type help for help, or exit to exit): ")
        match operation:
            case "+" | "-" | "/" | "*" | "**":
                pass
            case "%":
                #
                #   Because the two numbers for percentages aren't just number 1
                #   and number 2, we branch to this function instead, then just rerun the loop.
                #
                do_percentage()
                continue
            case "help":
                print("You must type in a valid operation, one of: +, -, /, *, **, %")
                continue
            case "exit" | "quit":
                shouldContinue = False
                continue
            case _:
                print("Unknown answer!")
                continue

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
