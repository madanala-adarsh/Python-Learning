# Build an AI batch-processing simulator

# Fixed-count simulation
document_count = 5
processed = 0
max_documents = 10

if document_count < 1 or document_count > max_documents:
    print("Invalid count; no processing")
else:
   for i in range(document_count):
        print(f"Processing document: {i}")
        processed += 1

print(f"Total processed: {processed}")


# Separate safe while-loop version (3 simulated attempts)
attempt = 1
while attempt <= 3:
    print(f"Attempt {attempt}")
    attempt += 1

# Additional challenge: int(input()) version (no try/except)
processed = 0
document_count = int(input("Enter document count: "))

if document_count < 1 or document_count > max_documents:
    print("Invalid count; no processing")
else:
    for doc_num in range(1, document_count + 1):
        print(f"Processing document {doc_num}")
        processed += 1

print(f"Total processed: {processed}")