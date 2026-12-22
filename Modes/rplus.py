file = open("student.csv", "r+")

data = file.read()

print("Old Data:")
print(data)

file.seek(0)

file.write("Ansh\n")

file.close()

print("Data updated successfully!")