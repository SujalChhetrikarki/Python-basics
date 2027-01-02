import json

with open("student.json", "r") as file:
    data = json.load(file)

print(data)

print("student Name:", data["Name"])
print("student Class:", data["Class"])
print("students Marks:", data["Marks"])