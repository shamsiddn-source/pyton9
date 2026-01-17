import json
with open("pr4.json", "r") as f:
    raqam = json.load(f)
yaxlit_ortacha = sum(raqam) // len(raqam)
ortacha = sum(raqam) / len(raqam)
print(f"{yaxlit_ortacha}, (aniq qiymat {ortacha}, bunday sonni yaxlitlab chiqaring.)")