n = int(input("Enter the value of n: "))
a = 0
b = 1
i = 0

print("Fibonacci Series:")

while i < n:
    print(a, end=" ")
    c = a + b
    a = b
    b = c
    i = i + 1