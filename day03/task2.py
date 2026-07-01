name = input(" Please enter your name: ")
try : #error handling using try except block
    marks = int (input(" Please enter your marks: percentage (0-100) "))
    if marks < 0:
        raise ValueError("Marks cannot be negative.")
    if marks > 100:
        raise ValueError("Out of range.")
except ValueError as e:
    print(f"Error: {e}")
    exit()
grade = ""
personalized_message = ""
if (90 <= marks <= 100 ): # if % is between 90 and 100, grade = A , 
    grade = "A"
    personalized_message = "Excellent Work!"
elif ( 80 <= marks <= 89 ): #if marks % is between 80 and 89, grade assigned is B
    grade = "B"
    personalized_message = "Good Job !  "
elif ( 70 <= marks <= 79 ): #if marks % is between 70 and 79 , grade is C 
    grade = "C"
    personalized_message = "Performance could be better "
elif ( 60 <= marks <= 69 ): #if marks is between 18 and 64, user is adult
    grade = "D"
    personalized_message = " Improvement required "
else : 
    grade = "F"
    personalized_message = "Poor performance ! Failed "

print(f"Hello {name}! Your grade is {grade} . {personalized_message}")
