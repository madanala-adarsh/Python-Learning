# Create and access the list

tasks = ["Install Python", "Create venv", "Learn lists", "Practice Python"]

print(f"The first task is: {tasks[0]}")

print(f"the last task using negative indexing is: {tasks[-1]}")

print(f"the first two tasks using slicing is: {tasks[0:2]}")

print(f"everything from the second item onward using slicing is : {tasks[1:]}")


#Modify the list

tasks[0]="Verify Python installation"

tasks.append("Submit assignment")

tasks.insert(2,"Review notes")

tasks.remove("Create venv")

removed_task= tasks.pop()

print(f"Updated tasks list: {tasks}")

print(f"Removed task is: {removed_task}")

# Inspect and search

scores = [78, 92, 65, 92, 88, 71]

print(f"Count of 92 in list is: {scores.count(92)}")

scores.sort()

print(f"Sorted list is: {scores}")

scores.reverse()
print(f"Reverse list is: {scores}")

scores_copy = scores.copy()

scores_copy.append(100)

print(scores)

print(scores_copy)


# Debug three list mistakes

