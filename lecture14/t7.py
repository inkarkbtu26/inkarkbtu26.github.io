import json

f = open("../cases.json", encoding = "utf-8")
cases = json.load(f)
f.close()

a = {}
for case in cases:
    s = case["client"]
    a[s] = a.get(s, 0) + 1
print(a)