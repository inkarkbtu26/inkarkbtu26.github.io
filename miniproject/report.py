import sqlite3

conn = sqlite3.connect('project.db')
cursor = conn.cursor()

cursor.execute('''
    SELECT t.name, COUNT(c.id)
    FROM contract_types t
    JOIN conditions c ON t.id = c.contract_type_id
    GROUP BY t.name
''')

rows = cursor.fetchall()

print("Отчёт: сколько условий у каждого вида договора")
print("-" * 40)

for row in rows:
    print(row[0], "—", row[1], "условий")

conn.close()