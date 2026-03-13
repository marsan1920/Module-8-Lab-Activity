
a = input("Enter the first value: ")
b = input("Enter the second value: ")

#Check whether they are equal
if a == b:
    print("The two values are equal.")
else:
    print("The two values are not equal.")

#Martin Sanchez
#March 12 2026
#Program takes two inputs from a user and prints whether they are equal or not.



a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))

#Calculate the sum
total = a + b

#Check the sum against 10
if total > 10:
    print("The sum is greater than 10.")
elif total < 10:
    print("The sum is less than 10.")
else:
    print("The sum is equal to 10.")

#Martin Sanchez
#March 12 2026
#Program takes two inputs from a user and prints whether the sum is greater than 10, less than 10, or equal to 10



numbers = [1, 2, 5, 7, 9]

if 5 in numbers:
    print("5 is in the list")
else:
    print("5 is NOT in the list")
    
#Martin Sanchez
#March 12 2026
#Program takesthat a list and prints if the value 5 is in that list.


    
def is_leap_year(year):
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    if year % 4 == 0:
        return True
    return False

#Ask the user for a year
year_input = int(input("Enter a year: "))

#Call the function and display the result
if is_leap_year(year_input):
    print(year_input, "is a leap year.")
else:
    print(year_input, "is NOT a leap year.")


#Martin Sanchez
#March 12 2026
#Program takes a year as a parameter and returns True if the year is a leap year, False if it is otherwise.




                  #Character class (your original)
class character:
    def __init__(self, nickname, weapons, weaknesses):
        self.nickname = nickname
        self.weapons = weapons
        self.weaknesses = weaknesses

    def get_model(self):
        return self.nickname

    def get_year(self):
        return self.weapons

    def get_color(self):
        return self.weaknesses

    def profile(self):
        return self.nickname, self.weapons, self.weaknesses


# Create your player
player1 = character('Dragon Slayer',
                    ['pan', 'paper', 'idea', 'rope', 'groceries'],
                    ['slow'])

#Task Checking System 

def check_task(task_name, required_items, blocked_debuff, player):
    print(f"\n=== Checking {task_name} ===")

#Check for missing items
    missing_items = [item for item in required_items if item not in player.weapons]

    if missing_items:
        print("0 Missing items:", missing_items)
    else:
        print("1 All required items collected")

#Check for blocking debuff
    if blocked_debuff in player.weaknesses:
        print(f"0 Cannot perform task due to debuff: {blocked_debuff}")
    else:
        print("1 No blocking debuffs")

#Final result
    if not missing_items and blocked_debuff not in player.weaknesses:
        print(f"Yes {task_name} can be completed!")
    else:
        print(f"No️ {task_name} cannot be completed.")


#Task 

task1_items = ['rope', 'coat', 'first aid kit']
task1_block = 'slow'

task2_items = ['pan', 'groceries']
task2_block = 'small'

task3_items = ['pen', 'paper', 'idea']
task3_block = 'confusion'


#Run

check_task("Task 1: Climb a mountain", task1_items, task1_block, player1)
check_task("Task 2: Cook a meal", task2_items, task2_block, player1)
check_task("Task 3: Write a book", task3_items, task3_block, player1)

#Martin Sanchez
#March 12 2026
#Program checks whether your game character has picked up all the items needed to perform certain tasks and checks against any status debuffs

