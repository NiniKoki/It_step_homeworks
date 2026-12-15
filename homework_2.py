#davaleba_1
input_1 = int(input("Enter first number(triangle's side): "))
input_2 = int(input("Enter second number(triangle's side): "))
hypotenuse = (input_1 ** 2 + input_2 ** 2) ** 0.5
area = (input_1 * input_2) / 2
print("Hypotenuse is: ", hypotenuse)
print("Area is: ", area)

#davaleba_2
seconds = int(input("Enter quantity of seconds "))
hours = seconds // 3600
minutes = (seconds % 3600) // 60
remaining_seconds = seconds % 60
print(f"{hours} hours, {minutes} minutes, {remaining_seconds} seconds")