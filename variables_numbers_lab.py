#Student Personal Information

student_name = "Anu"
student_age = 21

#Course Information
course_fee = 1500.0
is_enrolled = True

#Learning progess and perf metrics
practice_score = 0
Number_of_lessons_completed = 3


print(f"Student Name: {student_name}", f"Type of Student: {type(student_name)}")
print(f"Student Age: {student_age}", f"Type of Student: {type(student_age)}")
print(f"Course Fee: {course_fee}", f"Type of Course Fee: {type(course_fee)}")
print(f"Is Enrolled: {is_enrolled}", f"Type of Is Enrolled: {type(is_enrolled)}")     
print(f"Practice Score: {practice_score}", f"Type of Practice Score: {type(practice_score)}")
print(f"Number of Lessons Completed: {Number_of_lessons_completed}", f"Type of Number of Lessons Completed: {type(Number_of_lessons_completed)}")

#Invalid variable names

#2nd_student = "John"  # Invalid: Cannot start with a digit

#first-name = "Alice"  # Invalid: Hyphens are not allowed in variable names

# Part 2 — Update the record

# Why changing a variable does not require creating a new name:
# In Python, a variable name is a label/reference bound to an object in memory,
# not a fixed box locked to one value. Reassignment simply points the existing
# name to a new value keeping the code clean and avoiding unnecessary clutter.

old_practice_score = practice_score
practice_score = practice_score + 10
score_after_first_update = practice_score
practice_score = practice_score + 5

print("\n--- Part 2: Updated Record ---")
print("Old practice_score:", old_practice_score)
print("practice_score after +10:", score_after_first_update)
print("New practice_score (after +10, then +5):", practice_score)

is_enrolled = False
print("Updated is_enrolled status:", is_enrolled)


#Numerical Calculations

student_count = 4
course_fee  = 1500.0
discount = 500

total_fee = student_count * course_fee
final_fee = total_fee - discount
average_fee_per_student = final_fee / student_count
print(f"Total Fee: {total_fee}, Final Fee: {final_fee}, Average Fee per Student: {average_fee_per_student}")

#After changing the student count to 2

student_count = 2
total_fee = student_count * course_fee
final_fee = total_fee - discount
average_fee_per_student = final_fee / student_count
print(f"Total Fee: {total_fee}, Final Fee: {final_fee}, Average Fee per Student: {average_fee_per_student}")


