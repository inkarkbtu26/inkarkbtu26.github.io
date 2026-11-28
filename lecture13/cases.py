import sqlite3

con = sqlite3.connect("../firm.db")
sql = "Select number, client , amount from cases where status = 'в работе'"
rows = con.execute(sql)
count = 0
total = 0

for row in rows:
    print(row[0], row[1], row[2])
    count = count+1
    total = total + row[2]

print("Количество дел:", count)
print("Сумма дел:", total)

con.close()