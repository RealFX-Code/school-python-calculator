#!/usr/bin/env python3

#
#   These are global and will be used
#   across main() and do_percentage().
#

lastresult = None
history = []

def do_percentage():
    global lastresult
    global history
    # If we haven't run, we don't have the option to use the last result
    if lastresult == None:
        num1 = float(input(f"Base number:"))
    else:
        num1 = input(f"Base number (!! for last result ({lastresult:.9g})): ")
        if num1 == "!!":
            num1 = float(lastresult)
        else:
            num1 = float(num1)
    num2 = float(input("Percentage of base number : "))
    percent = (num1 / 100) * num2
    print(f"{num2:.9g}% of {num1:.9g} = {percent:.9g}")
    history.append(f"{num2:.9g}% of {num1:.9g} = {percent:.9g}")
    lastresult = percent


def main():
    global lastresult
    global history
    shouldContinue = True

    while shouldContinue:
        operation = input("Select your operation (Type help for help, exit to exit, or history to view calculator history): ")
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
            case "exit" | "quit" | "q":
                shouldContinue = False
                continue
            case "history" | "his" | "h":
                if len(history) == 0:
                    print("No history!")
                    continue
                print("Calculator history:")
                for entry in history:
                    print(f" - {entry}")
                continue
            case _:
                print("Unknown answer!")
                continue

        #
        #   Use float incase user wants to do partial numbers
        #

        num1 = float(0)
        # If we haven't run, we don't have the option to use the last result
        if lastresult == None:
            num1 = float(input("Type the first number : "))
        else:
            num1 = input(f"Type the first number (!! for last result ({lastresult:.9g})): ")
            if num1 == "!!":
                num1 = float(lastresult)
            else:
                num1 = float(num1)

        num2 = float(input("Type the second number: "))

        #
        #   Here I use {num1:.9g}. I'm not 100% sure what it does under the hood,
        #   but it makes the float printing use as few decimal points as possible.
        #   So for whole numbers you won't get a trailing .00
        #   And a half won't be .50 instead of .5
        #

        match operation:
            case "+":
                print(f"{num1:.9g} + {num2:.9g} = {num1+num2:.9g}")
                history.append(f"{num1:.9g} + {num2:.9g} = {num1+num2:.9g}")
                lastresult = float(num1+num2)
            case "-":
                print(f"{num1:.9g} - {num2:.9g} = {num1-num2:.9g}")
                history.append(f"{num1:.9g} - {num2:.9g} = {num1-num2:.9g}")
                lastresult = float(num1-num2)
            case "/":
                print(f"{num1:.9g} / {num2:.9g} = {num1/num2:.9g}")
                history.append(f"{num1:.9g} / {num2:.9g} = {num1/num2:.9g}")
                lastresult = float(num1/num2)
            case "*":
                print(f"{num1:.9g} * {num2:.9g} = {num1*num2:.9g}")
                history.append(f"{num1:.9g} * {num2:.9g} = {num1*num2:.9g}")
                lastresult = float(num1*num2)
            case "**":
                print(f"{num1:.9g} ** {num2:.9g} = {num1**num2:.9g}")
                history.append(f"{num1:.9g} ** {num2:.9g} = {num1**num2:.9g}")
                lastresult = float(num1**num2)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        import sys
        sys.exit(1)
