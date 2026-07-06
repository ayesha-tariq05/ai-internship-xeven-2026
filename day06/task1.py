"""  AI Internship Xeven Solutions   
                Task 1 Day 6 """
student_names=["Ayesha","Noor","Fatima","Mahrukh","Tahira"] #list created 
print("Orginal List: ",student_names) # printing the original list 
student_names.append("Abeera") # appending a new student to list 
print("List after appending Abeera: ",student_names)
student_names.insert( 3, "Hiba") # inserting a new student at 3rd index
print("List after inserting Hiba: ",student_names)
student_names.remove("Tahira") # removing a student from the list
print("Students list after removing Tahira " , student_names)
student_names.pop() #popping the last student from the student_names list 
print("Students list after popping the last element", student_names)
print ("Slicing (Only first 3 elements) : ", student_names[0:3]) # List slicing 
student_names.sort() # sorting the list in alphabetical order
print("Sorted list : ", student_names )
