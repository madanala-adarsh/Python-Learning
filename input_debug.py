# Observe an input error

age = int(input("Enter your age: "))
print(age + 1)

#Python's input() function always returns a string (str), regardless of whether you type letters, 
#numbers, or symbols. Because users can enter anything at the prompt, 
#Python does not guess the data type—it hands you the raw text ("25"). 
#When you try to evaluate "25" + 1, Python sees a string on the left and
#an integer on the right and stops because it cannot add text and numbers together.



#What happens: int() tries to convert the text 'twenty' into a base-10 integer, fails 
#because it contains letters instead of digits, and stops the program immediately.