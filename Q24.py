def count_vowels(s):
    return sum(char.low() in "aeiou" for char in s)
s = input("Enter a string: ")
print("Vowel count:", count_vowels(s))