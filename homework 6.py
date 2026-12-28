# Task 1
lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
sum = 0
for number in lst:
    sum += number
average = sum / len(lst)
print(sum)
print(average)
# 
lst_1 = ['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1]
lst_2 = []
for item in lst_1:
    if item not in lst_2:
        lst_2.append(item)
lst_1 = lst_2
print(lst_1)

# Task 2
import random
lst_3 = []

while len(lst_3) < 20:
    lst_3.append(random.randint(-50, 50))

lst_even = [item for item in lst_3 if item % 2 == 0]

print(lst_3)
print(lst_even)



# Task 3
persons = [
    ('Kelly', 'Simpson', 26),
    ('Erika', 'Stephens', 24),
    ('Cheryl', 'Dunn', 30),
    ('Amy', 'Larsen', 49),
    ('Christine', 'Gordon', 23),
    ('Monica', 'Huff', 38),
    ('David', 'Nixon', 36),
    ('Cindy', 'Escobar', 41),
    ('Cindy', 'White', 33), 
    ('Joel', 'Hall', 43),
    ('Steven', 'Winters', 28),
    ('Alex', 'Cole', 68),
    ('Alex', 'Smith', 32),
    ('Alex', 'White', 42),
    ('Brittany', 'Thompson', 18),
    ('Ernest', 'Young', 43),
    ('Traci', 'Wells', 38),
    ('Andrew', 'Flores', 61),
    ('Christopher', 'Lewis', 29),
    ('Kevin', 'Willis', 57),
    ('Kayla', 'Lucas', 28),
    ('Michelle', 'Rush', 43),
    ('Thomas', 'Mason', 37)
]

while True:
    name = input("what is your name?").capitalize()
    if name == 'Stop':
        break

    for t in persons:
        if t[0] == name:
            break
    else:
        print("your name is not in the list")
        continue

    surname = input("what is your surname?").capitalize()
    if surname == 'Stop':
        break

    for t in persons:
        if t[0] == name and t[1] == surname:
            print(t[-1])  # age
            break
    else:
        print("your surname is not in the list")