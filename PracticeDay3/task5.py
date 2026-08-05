# Count Numbers divisible by 3
starting_number = int(input("Enter any number: "))
ending_number = int(input("Enter any number: "))

count = 0

for i in range (starting_number, ending_number+1):
    if i%3 == 0:
        count = count + 1
    i = i + 1

print(f"The count of numbers divisible by 3 between {starting_number} to {ending_number}: {count}")