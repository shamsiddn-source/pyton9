import json

with open("pr1.json", "r", encoding="utf-8") as f:
    nums = json.load(f)

text = "".join(chr(n) for n in nums)

with open("output.json", "w", encoding="utf-8") as f:
    f.write(text)
