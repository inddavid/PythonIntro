#Function
def greet():
    print("God is good!\n")
    print("I Trust You God. \n")
    print("Please let me work for Viasat\n")
greet()


#Function with inputs. 
def friend(input):
    print(f"Hey {input}!")
friend("Santos")
friend("Jesus")


def life_in_weeks(age):
    years_remaining = 90 - age
    weeks_remaining = years_remaining * 52
    print(f"You have {weeks_remaining} weeks left")
life_in_weeks(20)



#Functions with more than 1 input. 
def greet_with(name, location):
    print(f"Hello {name}")
    print(f"How's the weather in {location}\n")

greet_with("Jeff", "Virginia")
greet_with("1st", "2nd") #Positional Argument - position of arguments matter.
greet_with(name="Dave", location="New Jersey") #Keyword Arguments

