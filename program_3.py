# Get input from the user
a = input("Enter the first number: ")
b = input("Enter the second number: ")

# Display values before swapping
print("Before swapping:")
print("First number:", a)
print("Second number:", b)

# Swap the values
a, b = b, a

# Display values after swapping
print("After swapping:")
print("First number:", a)
print("Second number:", b)