
# Accept account balances
a = float(input("Enter balance of account 1: "))
b = float(input("Enter balance of account 2: "))

# Display before swapping
print("\nBefore swapping:")
print("Account 1:", a)
print("Account 2:", b)

# Swap using temporary variable
temp = a
a = b
b = temp

# Display after swapping
print("\nAfter swapping:")
print("Account 1:", a)
print("Account 2:", b)
