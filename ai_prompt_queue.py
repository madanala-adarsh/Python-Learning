prompts = ["Summarize notes", "Translate text", "Answer question"]


prompts.append("Extract action items")


prompts.insert(0, "URGENT: Classify safety risk")

print("Initial queue:", prompts)

while len(prompts) > 0:
    next_job = prompts.pop(0)
    print(f"Processed: {next_job} | Remaining queue: {prompts}")

empty_queue = []
if len(empty_queue) > 0:
    job = empty_queue.pop(0)
    print("Processed from empty queue:", job)
else:
    print("Empty queue check passed: nothing to pop.")