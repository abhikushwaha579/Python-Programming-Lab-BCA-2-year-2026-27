employeeInfo = [
    (101, "Alice", 50000),
    (102, "Bob", 57000),
    (103, "Abhi", 700000000)
]

emId = int(input("Enter Your Id: "))

for emp in employeeInfo:
    if emId == emp[0]:
        print(emp)
        break
else:
    print("Employee not found")