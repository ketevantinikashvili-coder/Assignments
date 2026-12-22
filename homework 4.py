#Task 1
weight = int(input("What is your weight?"))
height = int(input("What is your height?"))
bmi = weight / height**2
if bmi < 19:
    print("underweight")
elif bmi <= 25:
    print("normalweight")
elif bmi > 25:
    print("overweight")

#Task 2
num1 = int(input("number 1:"))
num2 = int(input("number 2:"))
operator = input("operator:")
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
        print("please enter non-zero value")
else:
    print("Invalid operator")


#Task 3
a = int(input("first number: "))
b = int(input("second number: "))
c = int(input("third number: "))

if a == b or a == c or b == c:
    print("please enter different numbers")
else:
    if a > b and a > c:
        print("the largest number is", a)
    elif b > a and b > c:
        print("the largest number is", b)
    else:
        print("the largest number is", c)