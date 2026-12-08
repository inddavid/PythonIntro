import random
import my_module

print(my_module.my_favorite_number) # This will print the value of my_favorite_number from the my_module.py file. 


#This will produce a random whole number between 1 and 100 (inclusive).
random_num = random.randint(1, 100)
print(random_num)

random_float = random.uniform(0, 5) #This will produce a random float number between 0 and 5 (inclusive).
print(round(random_float, 2))



random_heads_tails = random.randint(0, 1) #This will produce a random whole number between 0 and 1 (inclusive).
if random_heads_tails == 0:
    print("Heads")
else:
    print("Tails")


#lists
fruits = ["Apple", "Banana", "Cherry"]
print(fruits[0])
print(fruits[-1])
fruits.append("Orange") #This will add "Orange" to the end of the list.
fruits.extend(["Mango", "Pineapple"]) #This will add "Mango" and "Pineapple" to the end of the list. Good for adding multiple items to a list.
print(fruits)


states_of_america = ["Delaware", "Pennsylvania", "New Jersey", "Georgia", "Connecticut", "Massachusetts", "Maryland", "South Carolina", "New Hampshire", "Virginia", "New York", "North Carolina", "Rhode Island", "Vermont", "Kentucky", "Tennessee", "Ohio", "Louisiana", "Indiana", "Mississippi", "Illinois", "Alabama", "Maine", "Missouri", "Arkansas", "Michigan", "Florida", "Texas", "Iowa", "Wisconsin", "California", "Minnesota", "Oregon", "Kansas", "West Virginia", "Nevada", "Nebraska", "Colorado", "North Dakota", "South Dakota", "Montana", "Washington", "Idaho", "Wyoming", "Utah", "Oklahoma", "New Mexico", "Arizona", "Alaska", "Hawaii"]
states_of_america.sort() #This will sort the list in alphabetical order.
#print(states_of_america)
print(len(states_of_america))
print(random.choice(states_of_america)) #This will choose a random state from the list.

#nested lists
fruits = ["Apple", "Banana", "Cherry"]
vegetables = ["Carrot", "Broccoli", "Spinach"]

food = [fruits, vegetables]
print(food) #This will print the nested list.
print(food[0][1]) #This will print "Banana" from the nested list
print(food[1][2]) #This will print "Spinach" from the nested list.





