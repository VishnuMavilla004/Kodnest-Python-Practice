# Sum of Digits
Number = int(input("Enter any 4 digit number: "))
sum_of_digits = 0

while Number > 0:
    sum_of_digits = sum_of_digits + Number % 10
    Number = Number // 10

print(f"The sum of digits: {sum_of_digits}")
