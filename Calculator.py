from rich import print
number1 = float(input("Enter the first number please "))
number2 = float(input("Enter the second number please "))
operator = input(("please enter an operator *,+,-,/ "))

if operator == "+":
    print(number1 + number2)

elif operator == "/":
    print(number1 / number2)

elif operator == "-":
    print(number1 - number2)

elif operator == "*":
    print(number1 * number2)

else:
    print("[red]syntax error[/red]")

print("[yellow]See you next time :)[/yellow]")