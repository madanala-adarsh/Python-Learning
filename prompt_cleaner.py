
#Test Case 1
raw_prompt = "   EXPLAIN python   python   " 

print(raw_prompt)
print(len(raw_prompt))

clean_raw_prompt=raw_prompt.strip()
clean_raw_prompt=clean_raw_prompt.lower()
replace_raw_prompt=clean_raw_prompt.replace("python","ai")

print(clean_raw_prompt)
print(f"Length of cleaned text:{len(clean_raw_prompt)}")
print("ai" in replace_raw_prompt)
print(replace_raw_prompt.split().count("ai"))
print(clean_raw_prompt.startswith("explain"))

print("-" * 30)
#Test Case 2
raw_prompt = "  HELLO PYTHON  "

print(raw_prompt)
print(len(raw_prompt))

clean_raw_prompt=raw_prompt.strip()
clean_raw_prompt=clean_raw_prompt.lower()
replace_raw_prompt=clean_raw_prompt.replace("python","ai")

print(clean_raw_prompt)
print(f"Length of cleaned text:{len(clean_raw_prompt)}")
print("ai" in replace_raw_prompt)
print(replace_raw_prompt.split().count("ai"))
print(clean_raw_prompt.startswith("explain"))

print("-" * 30)
#Test Case 3
raw_prompt = "   "

print(raw_prompt)
print(len(raw_prompt))

clean_raw_prompt=raw_prompt.strip()
clean_raw_prompt=clean_raw_prompt.lower()
replace_raw_prompt=clean_raw_prompt.replace("python","ai")

print(clean_raw_prompt)
print(f"Length of cleaned text:{len(clean_raw_prompt)}")
print("ai" in replace_raw_prompt)
print(replace_raw_prompt.split().count("ai"))
print(clean_raw_prompt.startswith("explain"))


