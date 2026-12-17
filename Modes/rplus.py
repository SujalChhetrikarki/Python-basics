file = open("student.txt", "r+")

data = file.read()

print("Old Data:")
print(data)

file.seek(0)

file.write("Name: Hari\n")

file.close()

print("Data updated successfully!")