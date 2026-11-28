x=0
for i in range (3):
    grade = int(input("Ведите оцеенку:"))
    x= round((x+grade)/3, 2)
print("Средняя оценка:", x)