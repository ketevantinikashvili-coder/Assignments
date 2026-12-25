# Task 1
n = int(input('please enter number:'))
factorial = 1
for i in range (1, n + 1):
    factorial = factorial * i
print(factorial)


# Task 2
for i in range (1, 10):
    for j in range (1, 10):
        print(f'{i} * {j} = {i * j}')


#Task 3
amount = 50
print(f"You have to pay {amount} GEL")
while amount > 0:
    banknote = int(input("please insert the banknote "))
    
    if banknote == 5 or banknote == 10 or banknote == 20:
        amount = amount - banknote
        if amount > 0:
            print(f'You have yo pay {amount} GEL')
        elif amount <= 0:
            change = amount * (-1)
            print(f'Your change is {change} GEL')
            break
    else:
        print("Please insert valid banknote")



