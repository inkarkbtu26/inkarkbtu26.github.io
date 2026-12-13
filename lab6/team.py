import json

f = open("../lab4/employees.json", encoding="utf-8") 
employees = json.load(f)
f.close()

print("Имя и должность:")
for e in employees:
    print(e["name"], e["position"])



salary = []
for e in employees:
    if e["salary"] > 600000:
        salary.append(e["name"])

print("Сотрудники с зарплатой > 600000:")
print(salary)
print("Количество:", len(salary))


dept = {}
for e in employees:
    d = e["department_id"]
    dept[d] = dept.get(d, 0) + 1

print("\nКоличество сотрудников по отделам:")
print(dept)


salary = 0
for e in employees:
    salary += e["salary"]

b = round(salary / len(employees))
print("Средняя зарплата:", b)