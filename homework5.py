student = {
    "name": "John",
    "age": 20,
    "height": 180,
}


enter_city=input("Введіть назву міста: ")
student.update({"city" : enter_city})
print(student)

print("="*100)

student["age"]=25
print(student)

print("="*100)

student.pop("height")
print(student)