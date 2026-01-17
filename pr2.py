import json

soz = input("soz kiriting: ")
with open("pr2.json", "r") as f:
    text = json.load(f)
for k, v in text.items():
    if soz in v:
        print(f"{soz}, sozi fayl ichida bor")
    else:
        print(f"{soz} sozi fayl ichida topilamadi")