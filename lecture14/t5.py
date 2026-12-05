import json

f = open("../cases.json", encoding = "utf-8")
cases = json.load(f)
f.close()

a = 0
for case in cases:
    if case["client"] == "ТОО Омега":
        a = a + 1
print("дела в ТОО Омега:", a)