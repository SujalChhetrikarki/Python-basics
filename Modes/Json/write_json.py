import json

data = {
    "Name": ["Gita", "Rita"],   
    "Class": [10, 10],
    "Marks": [88, 92]
}
with open("student.json", "w") as file:
 json.dump(data, file)

print("Data written to student.json successfully!")