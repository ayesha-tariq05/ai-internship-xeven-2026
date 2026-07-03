"""AI Internship Xeven Solutions
            Day 5 
    Machine Learning Basics
Decision Tables                    """
age = int(input("Please enter your age: "))
income = float(input("Please enter your income: "))
credit_score = float(input("Please enter your credit_score: "))
rejected = False

if (age < 18): # root node
    rejected = True
    print("Loan rejected ! Age less than required ")
elif(income < 30000): # intermediate nodes
    rejected = True
    print("Loan rejected ! Income less than required") 
elif(credit_score < 600):
    rejected = True
    print("Loan rejected ! Credit Score lower than required ")
else:
    print("Congratulations ! Loan approved!") # leaf node
