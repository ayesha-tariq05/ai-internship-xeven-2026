"""   Task 2 Day 6 """
student_names = ["Ayesha","Noor","Fatima","Mahrukh","Tahira"] #list created 
student_grades = [90 , 95 , 87 , 82 , 80] 
largest = max(student_grades) # using max fx to find the max grade and person who got max grades
largest_index = student_grades.index(largest) # locating the index at which the maximum grades are placed in list
print(f"The student {student_names[largest_index]} got maximum marks {largest} grades ")
lowest = min(student_grades) # finding the minimum grades 
lowest_index = student_grades.index(lowest) # locating the index which has the lowest grades
print(f"The student {student_names[lowest_index]} got minimum marks {lowest} grades ") # finding the person who has got the lowest grades
average = sum(student_grades)/len(student_grades) # finding the average grades 
print(f"The average grades are : {average} ")
for name,grade in zip(student_names, student_grades):
    if grade >= 50:  #listing the passed students 
        print ("The passed students are : " , name)
