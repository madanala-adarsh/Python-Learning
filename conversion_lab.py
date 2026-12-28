# Convert a supplied record

quantity = "4"
price = "25.5"
customer_id = 102

print(f"Quantity Type: {type(quantity)}")
print(f"Price Type: {type(price)}")
print(f"Customer ID Type: {type(customer_id)}")
print()

quantity = int(quantity)
price = float(price)
customer_id = str(customer_id)

total_price = quantity * price

print(f"Quantity Type: {type(quantity)}")
print(f"Price Type: {type(price)}")
print(f"Customer ID Type: {type(customer_id)}")
print(f"Total Price: {total_price}")

# Explicit and implicit conversion

# Part 2 — Explicit and implicit conversion

expr_1 = 5 + 2.5
expr_2 = int("25") + 5
expr_3 = float("12.5")
expr_4 = int(12.5)
expr_5 = str(25)

print(f"5 + 2.5 -> value: {expr_1}, type: {type(expr_1)}")
print(f'int("25") + 5 -> value: {expr_2}, type: {type(expr_2)}')
print(f'float("12.5") -> value: {expr_3}, type: {type(expr_3)}')
print(f"int(12.5) -> value: {expr_4}, type: {type(expr_4)}")
print(f"str(25) -> value: {expr_5}, type: {type(expr_5)}")

# Boolean conversion experiment

result1 = bool(0) #False
result2 = bool(1) #True
result3 = bool("") #False
result4 = bool("False") #True

print(result1)
print(result2)
print(result3)
print(result4)

#Debug invalid data
"""
print(int("hello"))

print(int("12.5"))

---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
Cell In[1], line 1
----> 1 print(int("hello"))
      3 print(int("12.5"))

ValueError: invalid literal for int() with base 10: 'hello'

"""

print(int("25"))

print(float("12.5"))

