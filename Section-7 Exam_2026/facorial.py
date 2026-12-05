def factorial(n):
    if n==0 or n==1 :
        return 1
    else :
        return n*factorial(n-1)



n = int(input("Enter a no. N "))
print("The Facotorial of ",n," is ",factorial(n))