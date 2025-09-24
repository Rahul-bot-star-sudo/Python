name=input("Enter your name: ")
hindi=int(input("Enter your hindi marks: "))
english=int(input("Enter your english marks: "))
maths=int(input("Enter your maths marks: "))    
science=int(input("Enter your science marks: "))
social=int(input("Enter your social marks: "))
total_marks=hindi+english+maths+science+social
percentage=(total_marks/500)*100  
print("Student Name: ",name)  
print("Total Marks: ",total_marks)
print("Percentage: ",percentage)
