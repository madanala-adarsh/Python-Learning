#AI evaluation score report


#Case-1
correct_answers = "18"
total_answers = "20"
threshold = "0.8"

correct_answers = int("18")
total_answers = int("20")
threshold = float("0.8")

accuracy = correct_answers / total_answers

percentage= accuracy *100

meets_threshold = accuracy >= threshold

print(f"Accuracy %: {accuracy}, Meets threshold: {meets_threshold}")

#Case-2
correct_answers = "8"
total_answers = "10"
threshold = "0.8"

correct_answers = int("8")
total_answers = int("10")
threshold = float("0.8")

accuracy = correct_answers / total_answers

percentage= accuracy *100

meets_threshold = accuracy >= threshold

print(f"Accuracy %: {accuracy}, Meets threshold: {meets_threshold}")

#Case-3
correct_answers = "3"
total_answers = "5"
threshold = "0.8"

correct_answers = int("3")
total_answers = int("5")
threshold = float("0.8")

accuracy = correct_answers / total_answers

percentage= accuracy *100

meets_threshold = accuracy >= threshold

print(f"Accuracy %: {accuracy}, Meets threshold: {meets_threshold}")