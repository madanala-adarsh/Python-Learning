# Replace repetition with a loop

# print("Hello!")
# print("Hello!")
# print("Hello!")
# print("Hello!")
# print("Hello!")

# i is the loop variable (or counter) that represents the current iteration number.

for i in range(5):
    print("Hello!")

# Understand range()

# 1. Sequence: 0, 1, 2, 3, 4
# start = 0(default)
# stop = 5
# step = 1(default)
for i in range(5):
    print(i)


# 2. Sequence: 1, 2, 3, 4, 5
# start = 1
# stop = 6
# step = 1(Default)
for i in range(1, 6):
    print(i)

# 3. Sequence: 0, 2, 4, 6, 8
# start = 0
# stop = 10
# step = 2
for i in range(0, 10, 2):
    print(i)

# 4. Sequence: 5, 10, 15, 20, 25
# start = 5
# stop = 30
# step = 5
for i in range(5, 30, 5):
    print(i)

"""
stop: In range(start, stop, step), stop acts as an upper bound (stop before reaching it),
so you set it one step past the final value you want printed.

"""

# Loop through text

word = "python"

for char in word:
    print(char)

print()

position = 1
for char in word:
    print(position, char)
    position += 1


# List preview

colors = ["red", "blue", "green"]

for color in colors:
    print(f"I like {color}")

# Build a safe while loop

count = 0

while(count<=4):
    print(f"Count is {count}")
    count+=1

# 1. What condition keeps the loop running?
# `count <=4 keeps the loop running while `count` is 0, 1, 2, 3, or 4, and stops once `count` reaches 4.
# 2. Which line prevents the loop from becoming infinite?
# `count += 1` increments `count` on each iteration so the condition eventually becomes False.

#Debug common loop mistakes

#Missing colon
"""

for i in range(5)
    print(i)

"""
for i in range(5):
    print(i)

# A — Missing colon: for headers must end with a colon (:) to start the loop block.
print()
#Wrong indentation
"""
for i in range(3):
print(i)

"""
for i in range(3):
    print(i)
print()
# B — Wrong indentation: statements inside a loop body must be indented (typically 4 spaces).
#Off-by-one
"""
for i in range(5):
    print(i)

"""  

for i in range(1,6):
    print(i)

# C — Off-by-one: range(5) starts at 0 and stops before 5; use range(1, 6) for 1 through 5.

##Final challenge: multiples report

for num in range(3, 31, 3):
    print(f"Multiple of 3: {num}")

#Negative start, stop and step challenge

print("Hello")

for i in range(-1, 6):
    print(i)
print()

for i in range(-2, 8,2):
    print(i)
print()

for i in range(-3, 0,):
    print(i)
print()

"""
Number of loop iterations: 7 (i takes the values -1, 0, 1, 2, 3, 4, 5).

Why "Hello" appears only once: print("Hello") is outside and before the for loop, so it runs once before iteration begins.

Why 6 never appears: range(start, stop) is exclusive of stop, so range(-1, 6) stops before reaching 6.
"""