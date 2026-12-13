def fee(amount):
    x = amount * 0.01
    if x < 2000:
        return 2000
    else:
        return x

print("Таблица госпошлины:")
for amount in range(100000, 1000001, 100000):
    print(amount, fee(amount))

while True:
    try:
        debt = int(input("Введите сумму долга: "))
        payment = int(input("Введите платёж в месяц: "))
        break
    except ValueError:
        print("Нужно ввести число")

month = 0
while debt > 0:
    month = month + 1
    if payment >= debt:
        debt = 0
    else:
        debt = debt - payment
    print("Месяц:" , month, "Остаток долга: " , debt)

print("Выплочено за" , month, "месяцев")


count = 0
total = 0
max = 0

while True:
    try:
        a = int(input("Введите сумму штрафа (0 — конец): "))
    except ValueError:
        print("Нужно ввести число")
        continue

    if a == 0:
        break

    count = count + 1
    total = total + a
    if a > max:
        max = a

print("Штрафов: ", count)
print("Сумма: ", total)
print("Наибольший: ", max)

