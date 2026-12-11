print("Hello"[0])
print("Hello"[2])
print("Hello"[-1])

#integer = whole #'s
print(123 + 3)

#large #'s. You can use _ for better readability
print(123_456_789 + 3_000_000)

#Float = decimal #'s
print(3.15 + 2.84)

#Boolean - True or False
print(True)
print(False)

#Check data type
print(type("Hello"))
print(type(123))
print(type(3.15))
print(type(True))

#type conversion
print(int(3.15))
print("My age: " + str(12)) #or bottom line without str() function
print("My age: " + "12\n")
      
#Mathetical operations
print(3 + 5)
print(3 - 5)
print(3 * 5)
print(6 / 2)
print(6 // 2) #removes decimal points
print(6 % 2) #modulus operator - returns remainder
print(2 ** 3) #2^3 = 8
print(1 )


bmi = 84 / 1.65**2
print(bmi)
print(int(bmi)) #converts float to int
print(round(bmi, 2)) #rounds to 2 decimal places
print(round(bmi, 5)) #rounds to 5 decimal places


#f-strings = An f-string is a way to put variables straight into a string. Put an f before the opening quote, then wrap any variable in {}.
score = 0
height = 1.75
isWinning = True
print(f"Your score is = {score}, your height is = {height}, you are winning = {isWinning}")



#TASK2
print("Welcome to the tip calculator!")
bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10, 12, or 15? "))
people = int(input("How many people to split the bill? "))
bill_with_tip = tip / 100 * bill + bill
print(bill_with_tip)
