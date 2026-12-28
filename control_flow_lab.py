#AI request prerequisite checks


service_active = True
question = "What is AI?"
max_characters = 80

cleaned_question = question.strip()
is_service_active = service_active
is_nonempty = cleaned_question != ""
is_within_limit = len(cleaned_question) <= max_characters

print("Checking AI request prerequisites...")
print(f"Service active             : {is_service_active}")
print(f"Cleaned text nonempty      : {is_nonempty}")
print(f"Cleaned length within limit: {is_within_limit}")
print("Prerequisite check complete.")