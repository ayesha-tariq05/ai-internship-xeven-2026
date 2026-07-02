"""     AI internship day 4 
                Task 2
    Multi operation calculator      """
first_number =  float(input("Enter first number : "))
second_number = float(input("Enter second number : "))
choice = ""
while True:
    try:
        operation =  input("Choose an operation ( +,-,*,/,%,**)")
        if (operation not in ('+', '-', '*', '/', '%', '**')):
            raise ValueError("Invalid operator chosen")
    except ValueError as e:
        print (f"Error : {e}") 
        
#while(operation):
    if(operation == '+'):
        sum = first_number + second_number
        print(f"{first_number} + {second_number} = {sum}")
        choice = input("Do you want me to perform any other operation (y/n)?")
        
    elif(operation == '-'):
        difference = first_number - second_number 
        print(f"{first_number} - {second_number} = {difference}")
        choice = input("Do you want me to perform any other operation (y/n)?")
    elif(operation == '*'):
        product = first_number * second_number 
        print(f"{first_number} * {second_number} = {product}")
        choice = input("Do you want me to perform any other operation (y/n)?")
    elif(operation == '/'):
        try:
            quotient = first_number / second_number
            if(second_number == 0):
                raise ZeroDivisionError("Division by 0 is not possible")
        except ZeroDivisionError as e:
            print (f" Error : {e}")
        print(f"{first_number} / {second_number} = {quotient}")
        choice = input("Do you want me to perform any other operation (y/n)?")
    
    elif(operation == '**'):
        exponent = first_number ** second_number
        print(f"{first_number} ** {second_number} = {exponent}")
        choice = input("Do you want me to perform any other operation (y/n)?")
    elif(operation == '%'):
        mod = first_number % second_number
        print(f"{first_number} % {second_number} = {mod}")
        choice = input("Do you want me to perform any other operation (y/n)?")
    else:
        print("Error: Invalid operator")
    if choice in ("N", "n"):
        break



    
    
    
