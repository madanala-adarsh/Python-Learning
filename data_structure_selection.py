#one example for each data structure in python

#list

fruits = ["orange","apple","mango"]

#dictionary
student_details={

    "name":"adarsh",
    "course":"Ai mastery"
}

#tuple

student_marks=(100,78,98)

#set

fruits = {"orange","apple","mango","mango"}

print("List:", fruits, "| type:", type(fruits))
print("Dictionary:", student_details, "| type:", type(student_details))
print("Tuple:", student_marks, "| type:", type(student_marks))
print("Set:", fruits, "| type:", type(fruits))

# Zero-based indexing check

fruits = ["orange","apple","mango","Pineapple"]

for i in range(len(fruits)):
    print(fruits[i])