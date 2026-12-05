def check_odd_even(num):
    if num % 2 == 0 :
        print("Even Number")
    elif num % 2 != 0 :
        print("Odd number ")
    else :
        print("You Entered Invalid number")


num  =int(input("Enter number to check even or odd : "))
check_odd_even(num)
       