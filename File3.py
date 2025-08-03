num1 = 100
num2 = int(input("Enter a number: "))

if num2 >= num1:
    print("The number is greater than or equal to 100.")
    if num2%2 == 0:
        print("The number is even.")
    else:
        print("The number is odd.")
else:
    print("The number is less than 100.")

print("End of the program.")