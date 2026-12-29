# Apply the concept to AI

prompts = ["Summarize", "Translate", "Summarize"]
model = {"name": "demo-model", "ready": True}
box = (100, 50, 300, 200)
tags = {"python", "ai"}

print("First prompt:", prompts[0])
print("Model name:", model["name"])

x1, y1, x2, y2 = box
print("Bounding box coordinates:", x1, y1, x2, y2)
print("Unique tags:", tags)

prompts.append("Extract keywords")
model["ready"] = False

print("Updated prompts:", prompts)
print("Updated model ready flag:", model["ready"])