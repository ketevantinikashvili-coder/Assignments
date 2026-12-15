# Task 1
a = int(input("Enter length of first leg: ")) #კათეტი 1
b = int(input("Enter length of second leg: ")) #კათეტი 2
c = (a**2 + b**2)**0.5 #ჰიპოთენუზა
S = a*b/2 #ფართობი
print("Length of hypotenuse is", int(c))
print("Area is", int(S))
print("End of the program")

#Task 2
seconds = int(input("Seconds: "))
hour = seconds // 3600
min = (seconds % 3600) // 60
sec = seconds % 60
print(seconds, "is", hour, "hours", min, "minutes and", sec, "seconds")
