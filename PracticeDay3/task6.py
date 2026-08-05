# Count Vowels in a String
text = input("Enter any text: ")
vowel_count = 0

for i in text:
    if i == 'a' or i == 'e' or i == 'i' or i == 'o' or i == 'u' or i == 'A' or i == 'E' or i == 'I' or i == 'O' or i == 'U' :
        vowel_count = vowel_count + 1

print(f"The count of vowels in a string: {vowel_count}")