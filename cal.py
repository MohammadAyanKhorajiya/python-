print("Welcome to My Simple Calculator!")

num1 = float(input("ENTER A NUM 1: "))
num2 = float(input("ENTER A NUM 2: "))
operation = input("which opration you want(ADD, SUBSTRACTION,MULTIPY,DIVISION,MODULO) ")

if operation == "ADD":
    result = num1 + num2
    print("Answer:", result)
elif operation == "SUBSTRACTION":
    result = num1 - num2
    print("Answer:", result)
elif operation == "MULTIPY":
    result = num1 * num2
    print("Answer:", result)
elif operation == "DIVISION":
    result = num1 / num2
    print("Answer:", result)
elif operation == "MODULO":
    result = num1 % num2
    print("Answer:", result)
else:
    print("YOU CAN ENTER ONLY ARITHMATIC OPRATION  OR ENTER IN CAPITAL FORM!!")