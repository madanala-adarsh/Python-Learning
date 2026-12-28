#AI prompt collection form

topic = input("Enter topic:")

audience= input("Enter audience")

tone=input("Enter tone:")

prompt=f"Explain {topic} to {audience} in a {tone} tone"

cleaned_prompt = prompt.strip()

print(f"\nPrompt: {cleaned_prompt}")
print(f"Character count: {len(cleaned_prompt)}")
