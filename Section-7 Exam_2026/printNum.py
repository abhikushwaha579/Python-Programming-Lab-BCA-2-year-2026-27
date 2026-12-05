a=int(input("Enter first number : "))
b=int(input("Enter 2rd number : "))

for i in range (1,1000):
    if i % a ==0 and i % b == 0 :
        print(i)
        break