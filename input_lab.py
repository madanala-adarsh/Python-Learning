# Student registration terminal

Name = input("Enter your name")
City = input("Enter your city")
course = input("Enter your course")
age = int(input("Enter you age"))

age_next_year = age + 1

print("\n--- Registration Summary ---")
print(f"Name          : {Name}")
print(f"City          : {City}")
print(f"Course        : {course}")
print(f"Current Age   : {age}")
print(f"Age Next Year : {age_next_year}")


