#davaleba_1
weight = float(input("Enter weight: "))
height = float(input("Enter height: "))

bmi = weight / (height * height)

print(bmi)

if bmi < 19:
    print("Underweight")
elif bmi <= 25:
    print("Normalweight")
else:
    print("Overweight")

#davaleba_2
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

operator = input("Enter operator (+, -, *, /): ")

while operator not in ["+", "-", "*", "/"]:
    print("Incorrect character! Please try again.")
    operator = input("Enter operator (+, -, *, /): ")

if operator == "+":
    print(num1 + num2)
elif operator == "-":
    print(num1 - num2)
elif operator == "*":
    print(num1 * num2)
elif operator == "/":
    if num2 != 0:
        print(num1 / num2)
    else:
        print("Cannot divide by zero")

#davaleba_3
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a == b or a == c or b == c:
    print("Enter different numbers")
elif a > b and a > c:
    print(a)
elif b > a and b > c:
    print(b)
else:
    print(c)