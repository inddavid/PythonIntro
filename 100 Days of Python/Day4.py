import random
import my_module

print(my_module.my_favorite_number)


#This will produce a random whole number between 1 and 100 (inclusive).
random_num = random.randint(1, 100)
print(random_num)

random_float = random.uniform(0, 5) #This will produce a random float number between 0 and 5 (inclusive).
print(round(random_float, 2))




