"""     AI internship day 4 
                Task 1
            Login system  
                                                                """
while True: # while loop to repeatedly ask the same question until valid input is entered
    try:
        user_name = input(" Please enter your Username. Username must contain at least 5 characters. ")
        if (len(user_name) < 5): # checking the length of user_name
            raise ValueError ("User name must consist of at least 5 characters. ") # using try except block to handle the exceptions 
        break
    except ValueError as e :
        print (f" Error : {e}")
while True:
    try: # using try except to handle exceptions in password
        password = input("Please enter your password. The password must consist of at least 8 characters. ")
        if (len(password) < 8):
            raise ValueError ("Password must consist of at least 8 characters. ")
        break
    except ValueError as e :
        print (f" Error : {e}")
while True:
    try : # using try except to handle exceptions in age
        age = int (input("Please enter your age : "))
        if(0 <= age < 18):
            raise ValueError ("Age must be 18 or above. ")
        if(age < 0):
            raise ValueError ("AGe cannot be negative. ")
        break
    except ValueError as e :
        print (f" Error : {e}")
if ((len(user_name) >= 5 and len(password) >= 8  and age >= 18)):
    print("Permission granted ! Successfully Logged in... ")