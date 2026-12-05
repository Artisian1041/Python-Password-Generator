#!/bin/python3                                                                                                                                                                            
import secrets
import string

# user input questions
keyword = input("Insert a keyword to use: ")
num_digits = int(input("Insert a number of numbers to use: "))
num_specials = int(input("Insert a number of special characters to use: "))

# replacements for the keyword the user gives for special charcter salting
replacements = {
    'a': '@',
    'i': '!',
    's': '$',
    'e': '3',
    'o': '0',
    't': '+',
    'l': '1',
    'p': 'q',
    'q': 'p'
}

# runs through the dictionary list of replacement characters
keyword = keyword.lower()
keyword_chars = list(keyword)
eligible_indices = [
    i for i, char in enumerate(keyword_chars)
    if char.lower() in replacements
]

num_to_replace = min(num_specials, len(eligible_indices))
chosen_indices = secrets.SystemRandom().sample(eligible_indices, num_to_replace)

for i in chosen_indices:
    original_char = keyword_chars[i].lower()
    keyword_chars[i] = replacements[original_char]

modified_keyword = "".join(keyword_chars)

parts = [modified_keyword]
parts.extend(secrets.choice(string.digits) for _ in range(num_digits))

secrets.SystemRandom().shuffle(parts)

password = "".join(parts)
print(password)                     
