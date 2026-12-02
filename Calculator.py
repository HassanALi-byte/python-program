 import numpy as np

number_1=float(input("Enter the first number: "))
number_2=float(input("Enter the second number: "))

print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")
print("5. Power")
print("6. Square Root")

choice=int(input("Choose an operation (1-6): "))

if choice==1:
    print("Result:", np.add(number_1, number_2))

elif choice==2:
    print("Result:", np.subtract(number_1, number_2))

elif choice==3:
    print("Result:", np.multiply(number_1, number_2))

elif choice==4:
    if number_2 != 0:
        print("Result:", np.divide(number_1, number_2))
    else:
        print("Cannot divide by zero.")

elif choice==5:
    print("Result:", np.power(number_1, number_2))

elif choice==6:
    if number_1 >= 0:
        print("Square root:", np.sqrt(number_1))
    else:
        print("Cannot calculate square root of a negative number.")

else:
    print("Invalid choice.")
