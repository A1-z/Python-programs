# Ask user for a number
num = int(input("Enter a number: "))

# Find sum of digits
sum_of_digits = 0
for digit in str(num):
    sum_of_digits += int(digit)

# Check if the number is divisible by the sum of its digits
if num % sum_of_digits == 0:
    print(num, "is a Harshad Number.")
else:
    print(num, "is not a Harshad Number.")
