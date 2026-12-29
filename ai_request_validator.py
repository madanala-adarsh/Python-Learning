#AI request validation engine

service_active = False
question = input("Enter question: ")
max_characters = 80

cleaned_question = question.strip()
cleaned_length = len(cleaned_question)

if not service_active:
    decision = "Service unavailable"
elif cleaned_length == 0:
    decision = "Question cannot be empty"
elif cleaned_length > max_characters:
    decision = "Question too long"
else:
    decision = "Question accepted"

print(f"Decision: {decision}")
print(f"Cleaned length: {cleaned_length}")