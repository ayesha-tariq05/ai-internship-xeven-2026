name = input(" Please enter your name: ")
try : #error handling using try except block
    age = int (input(" Please enter your age: "))
    if age < 0:
        raise ValueError("Age cannot be negative.")
    if age > 120:
        raise ValueError("Enter realistic age.")
except ValueError as e:
    print(f"Error: {e}")
    exit()
category = ""
personalized_message = ""
if (0 < age < 13 ): # if age is less than 13 , user is child
    category = "Child"
    personalized_message = "As a child , you should play games and watch cartoons "
elif ( 13 <= age <= 17 ): #if age is between 13 and 17, user is teenager
    category = "Teenager"
    personalized_message = "As a teenager, you have many opportunities ahead in school  "
elif (age >= 18 and age <= 64 ): #if age is between 18 and 64, user is adult
    category = "Adult"
    personalized_message = "As an adult you should be a responsible citizen and follow traffic rules  "
else : 
    category = "Senior"
    personalized_message = "As a senior citizen, you have many rights  "

print(f"Hello {name}! You are a {category}. {personalized_message}")

