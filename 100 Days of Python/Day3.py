# > Greater than
# < Less than
# >= Greater than or equal to
# <= Less than or equal to
# == Equal to
# != Not equal to

# If/elif/else
print("Welcome to the rollercoaster!")
height = int(input("What is your height in feet? "))
bill = 0

if height >= 4:
    print("You can ride the rollercoaster!")
    age = int(input("What is your age? "))
    if age <= 12:
        bill = 5
        print("Child tickets are $5.")
    elif age <= 18: #else if statement
        bill = 7
        print("Youth tickets are $7.")
    elif age >= 45 and age <= 55:
        print("Ride is on us! Enjoy the ride.")
    else:
        bill = 12
        print("Adult tickets are $12.")

    photos = input("Do you want a photo taken? Y or N. ")
    if photos == "Y":
        bill += 3

    print(f"Your final bill is ${bill}.")

else:
    print("Sorry, you have to grow taller before you can ride.")






print("Welcome to Python Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ")
pepperoni = input("Do you want pepperoni on your pizza? Y or N: ")
extra_cheese = input("Do you want extra cheese? Y or N: ")

bill = 0
if size == "S":
    bill += 15
elif size == "M":
    bill += 20
elif size == "L":
    bill += 25
else:
    print("Invalid size. Please choose S, M, or L.")
if pepperoni == "Y":
    if size == "S":
        bill += 2
    else:
        bill += 3
if extra_cheese == "Y":
    bill += 1

print(f"Your final bill is: ${bill}.")




print(6 % 2) #modulus operator - returns remainder
number = int(input("Which number do you want to check? "))
if number % 2 == 0:
    print("This is an even number.")
else:
    print("This is an odd number.")





math_score = int(input("What is your maths score? "))
english_score = int(input("What is your english score? "))
if math_score >= 90:
    if english_score >= 90:
        print("You're good at everything")
    else:
        print("You're good at math")
