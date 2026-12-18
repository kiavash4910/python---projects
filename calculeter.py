num1 = float(input("enter num 1 :   "))
amaliat = input("+ _ * / ")
num2 = float(input("enter num 2 :   "))


if amaliat == "+":
    print(num1 + num2)

elif amaliat == "-":
    print(num1 - num2)

elif amaliat == "*":
    print(num1 * num2)

elif amaliat == "/":
    if num2 == 0:
        print("HAMCHIN CHIZY MOMKEN NIS")
    else:
        print(num1 / num2)

else:
    print("Invalid operation")
