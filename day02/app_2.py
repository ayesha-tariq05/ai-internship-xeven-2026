"""                     Task 2
                Interactive Calculator          """
try:
    first_number = int (input("Please enter a number: "))
    second_number = int (input("Please enter another number: "))
except: 
    print("Please enter a valid integer.")
sum = first_number + second_number # adding first_number and second_number
difference = first_number - second_number # subtracting first_number and second_number
product = first_number * second_number # multiplying first_number and second_number
quotient = first_number // second_number # dividing first_number and second_number
print (f"The sum of {first_number} and {second_number} is : ", sum)
print (f"The difference of {first_number} and {second_number} is : ", difference)
print (f"The product of {first_number} and {second_number} is : ", product)
print (f"The quotient of {first_number} and {second_number} is : ", quotient)

