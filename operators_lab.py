# Strings and labels

first_name = "Praveen"
last_name = "Rao"
course = "Python for AI"

full_name = first_name + " " + last_name

print(full_name)

print(len(full_name))


separator = " - " * 25

print(separator)
print("COURSE Report")
print(separator)
print(f"Full Name: {full_name}")
print(f"Name length: {len(full_name)}")
print(f"course: {course}")
print(separator)

is_long_name = len(full_name) > 5

is_course_python = course.lower() == "python for ai"

print(f"Is long name: {is_long_name}")
print(f"Is Python course: {is_course_python}")

#Arithmetic and order of operations
course_fee = 12000
discount_percent = 10
tax_percent = 18

discount_amount = (discount_percent / 100) * course_fee
price_after_discount = course_fee - discount_amount
tax_amount = (tax_percent / 100) * price_after_discount
final_price = price_after_discount + tax_amount

print(f"Discount amount: {discount_amount}")
print(f"Price after discount: {price_after_discount}")
print(f"Tax amount: {tax_amount}")
print(f"Final price: {final_price}")

expr_without_parens = 2 + 3 * 4

expr_with_parens = (2 + 3) * 4

#According to the order of operations, multiplication is performed before addition. Therefore, in the expression without parentheses, 3 * 4 is calculated first, resulting in 12. Then, 2 + 12 is evaluated, giving a final result of 14.

# Division operators

students = 23
team_size = 5

print(students / team_size) # this gives a float result
print(students // team_size) # this gives an integer result
print(students % team_size) #this gives the remainder of the division

# Comparison operators

age = 21
score = 78

print(age == 21)
print(age != 18)
print(age > 18)
print(score <= 75)
print(score > 90)
print(score <= 78)

# age = 21 is assignment: it stores the value 21 inside the variable named age.
# age == 21 is comparison: it checks whether age is equal to 21 and returns True or False.

#Logical operators

has_completed_basics = True
has_submitted_assignment = True
is_banned = False

eligible_for_next_topic = has_completed_basics and has_submitted_assignment

needs_attention = (not has_submitted_assignment) or (score < 60)

can_access_course = not is_banned

print("eligible_for_next_topic:", eligible_for_next_topic)
print("needs_attention:", needs_attention)
print("can_access_course:", can_access_course)


#Truth-table check

print(True and True)
print(True and False)  # noqa: SIM223
print(False or True)  # noqa: SIM222
print(False or False)
print(not True)
print(not False)
# and: Returns True only if both conditions are True.
# or: Returns True if at least one condition is True.
# not: Flips the Boolean value (True becomes False, and False becomes True).

#Assignment shortcuts

practice_score = 50

practice_score += 10

print(practice_score)

practice_score *= 2

print(practice_score)
