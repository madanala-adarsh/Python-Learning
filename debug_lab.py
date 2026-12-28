print("Hello Python")


"""
  Cell In[1], line 1
    print("Hello Python"                        ^
_IncompleteInputError: incomplete input
"""

print("Welcome")

"""
# %%
print("Welcome)
SyntaxError: unterminated string literal (detected at line 1)
"""

name = "Riya"
print(name)

"""
NameError                                 Traceback (most recent call last)
Cell In[5], line 2
      1 name = "Riya"
----> 2 print(Name)

NameError: name 'Name' is not defined
"""

#Before

userName="Riya"
score=20
print( userName )
print(score+5)

#After

user_name = "Riya"
score = 20
print(user_name)
print(score + 5)

# Readability: Adding spaces around = and +, and removing extra spaces inside print(), makes the code cleaner and easier to scan.
# Preventing a naming error: Using the exact same snake_case spelling (user_name) in both the assignment and print() prevents a NameError.
