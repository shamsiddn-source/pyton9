import json
with open("pr3.json", "r") as f:
    kata = json.load(f)
for k, v in kata.items():
    print(v.title())