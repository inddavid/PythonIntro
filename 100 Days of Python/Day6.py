#Functions, Code Blocks and While Loops

def my_function():
    name = "World"
    print(f"Hello, {name}!")
    print("MERRY CHRISTMAS!!\n")

    a = 5
    b = 7
    total = a + b
    print(f"The sum of {a} and {b} is {total}.")


#call function
my_function()





#https://reeborg.ca/reeborg.html?lang=en&mode=python&menu=worlds%2Fmenus%2Freeborg_intro_en.json&name=Hurdle%203&url=worlds%2Ftutorial_en%2Fhurdle3.json
#Example1 of robot jumping over wall:
# def turn_right():
#     turn_left()
#     turn_left()
#     turn_left()

# def jump():
#     move()
#     turn_left()
#     move()
#     turn_right()
#     move()
#     turn_right()
#     move()
#     turn_left()
   
# number_of_hurdles = 6
# while number_of_hurdles > 0:
#     jump()
#     number_of_hurdles -= 1
#     print(number_of_hurdles)



#Hurdle3 of robot getting to goal:
# def turn_right():
#     turn_left()
#     turn_left()
#     turn_left()

# def jump():
#     turn_left()
#     move()
#     turn_right()
#     move()
#     turn_right()
#     move()
#     turn_left()
   
# while not at_goal():
#     if wall_in_front():
#         jump()
#     else:
#         move()
    


#Hurdle4 example
# def turn_right():
#     turn_left()
#     turn_left()
#     turn_left()

# def jump():
#     turn_left()
#     while wall_on_right():
#         move()
#     turn_right()
#     move()
#     turn_right()
#     while front_is_clear():
#         move()
#     turn_left()
   
# while not at_goal():
#     if wall_in_front():
#         jump()
#     else:
#         move()
    


#Maze example
# def turn_right():
#     turn_left()
#     turn_left()
#     turn_left()

    
# while not at_goal():
#     if right_is_clear():
#         turn_right()
#         move()
#     elif front_is_clear():
#         move()
#     elif wall_in_front():
#         turn_left()