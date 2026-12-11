#for loop
fruits = ["Apple", "Peach", "Pear"]
for funkyname in fruits:
    print(funkyname)
    print("Hello")


#sum 
students_scores = [18, 20, 15, 17, 19, 101]
total_score = sum(students_scores)
print(total_score)
print(f"The total score of all students is: {total_score}")

#picking max score example
max_score = 0
for score in students_scores:
    if score > max_score:
        max_score = score
print(max_score)


#range function with for loop
range(1, 11)
for number in range(1, 11, 2): #notice it doesn't pick the last number (11) and skips by 2. 
    print(number)


total = 0
for number in range(1, 101):
    total += number
print(total)




for number in range(1, 101):
    if number % 3 == 0 and number % 5 == 0:
        print("FizzBuzz")
        
    elif number % 3 == 0:
        print("Fizz")
        
    elif number % 5 == 0:
        print("Buzz")
        
    else:
        print(number)



        