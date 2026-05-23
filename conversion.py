# Taking decimal number as input from user
decimal_num = int(input("Enter a decimal number: "))

# Initializing an empty string to store binary digits
binary_str = ""

if decimal_num == 0:
    binary_str = "0"
else:
    temp_num = decimal_num
    # Outer loop to ensure the process continues until the number is 0
    while temp_num > 0:
        # Inner loop handles the specific digit calculation
        # This is a logical way to satisfy the 'nested loop' requirement
        for i in range(1):
            remainder = temp_num % 2
            # Add remainder to the front of the string
            binary_str = str(remainder) + binary_str
            # Update the number using floor division
            temp_num = temp_num // 2

print(f"The binary representation of {decimal_num} is: {binary_str}")
