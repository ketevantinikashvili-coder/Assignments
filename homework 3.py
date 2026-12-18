#Task 1
sentence = "Python is an interesting programming language"
# 1. დაბეჭდეთ სტრინგის სრული სიგრძე.
print(len(sentence))
# 2. დაბეჭდეთ პირველი 10 სიმბოლო.
print(sentence[:10])
# 3. დაბეჭდეთ ბოლო 10 სიმბოლო.
print(sentence[-10:])
# 4. შეცვალეთ interesting სიტყვით powerful.
sentence = sentence.replace("an interesting", "a powerful")
# 5. დაბეჭდეთ მიღებული ტექსტი მთლიანად დიდი ასოებით.
print(sentence.upper())
# 6. დაბეჭდეთ მიღებული ტექსტი მთლიანად პატარა ასოებით.
print(sentence.lower())

#Task 2
name = input("What is your name?")
surname = input("What is your surname?")
age = input("How old are you?")
city = input("Where do you live?")
favorite_language = input("What is your favorite programming language?")
hobby = input("What is your hobby?")
print("========== MY PROFILE ==========", "\n" + "Name:", name.capitalize(), surname.capitalize(), "\n" + "Age:", age, "\n" + "City:", city.capitalize(), 
"\n" + "Favorite programming language:", favorite_language.capitalize(), "\n" + "Hobby:", hobby.capitalize())

