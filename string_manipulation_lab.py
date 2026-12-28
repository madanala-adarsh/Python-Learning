# Concatenation and f-strings

first_name = "teja"
last_name = "mahesh"
age = 29


full_name = first_name + " " + last_name

print(f"Hello! {full_name}")

print(f"My name is {full_name} and I am {age} years old.")

# String repetition

separator = "-" * 30

print(separator)

# Change text case

course_name = "python programming for ai"

print(f"Upper Case: {course_name.upper()}")
print(f"Lower Case: {course_name.lower()}")
print(f"Title Card: {course_name.title()}")

# Clean messy strings

messy_name = "  Python Learner  "
price = "$19.99"
print("--Original Values--")
print(messy_name)
print(price)
messy_name = messy_name.strip()
price = price.strip("$")
print("--Modified Values--")
print(messy_name)
print(price)


# Search inside text

message = "I love Python programming with Python"

print("Python" in message)
print(message.startswith("I"))
print(message.endswith("Python"))
print(message.find("Python"))
print(message.count("Python"))

# .find("Python") returns 7 (first index where "Python" starts, 0-based).
# .count("Python") returns 2 (non-overlapping, case-sensitive occurrences in messag,e).

# Replace text

new_message = message.replace("Python", "AI")

print(message)

print(new_message)

# Fix two common string mistakes

name = "Alice"

message_without_f = "Hello {name}"

print(name)
print(message_without_f)

message_with_f = f"Hello {name}"

print(message_with_f)

# Without the 'f' prefix, Python treats {name} as plain text instead of a variable placeholder.

# Quotes and apostrophes

str_double = "It's Python"
str_single_escaped = "It's Python"

print(str_double)
print(str_single_escaped)

# Mini cleanup challenge

raw_text = "  welcome to python programming with python   "

clean_raw_text = raw_text.strip()
title_raw_text = raw_text.title()
print(title_raw_text)
title_raw_text = title_raw_text.replace("Python","ai")
print(title_raw_text)
print(title_raw_text.count("ai"))



