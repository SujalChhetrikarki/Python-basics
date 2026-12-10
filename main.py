import student
 
student.display_student("Sujal",23)
result = student.add(10,5)
print("Sum:",result)

file = open("student.txt","r")
data = file.read()
print("File Data:",data)
file.close()