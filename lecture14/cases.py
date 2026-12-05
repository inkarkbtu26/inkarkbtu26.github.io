import json

f = open("../cases.json", encoding = "utf-8")
cases = json.load(f)
f.close()

print(len(cases))
print(cases[0]["number"], cases[0]["client"])

for c in cases:
    print(c["number"])