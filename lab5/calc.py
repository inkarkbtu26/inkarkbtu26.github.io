def fee(amount):
    x = amount*0.01
    if x < 2000:
        return 2000
    else:
        return x 
print(fee(500000))
print(fee(100000))


def consult(hours, client):
    price = hours * 15000
    if client == "студент":
        price = price * 0.5 
    return price 
print(consult(2, "студент"))
print(consult(2, "компания"))


def fine(speed, limit):
    exceed = speed - limit 
    if exceed <= 10:
        return 0
    elif exceed <= 20:
        return 15000 
    else:
        return 40000
print(fine(65, 60))
print(fine(75, 60))
print(fine(90, 60))

def meeting_room(hours, day):
    price = hours * 10000
    if day == "суббота" or day == "воскресенье":
        price = price * 1.5
    if price > 50000:
        price = price * 0.9
    return price
print(meeting_room(2, "суббота"))
print(meeting_room(3, "воскресенье"))


print("1 госпошлина, 2 консультация, 3 штраф за скорость, 4 аренда переговорной")

try:
    choice = int(input("Что считаем? "))
    if choice == 1:
        amount = int(input("Сумма иска: "))
        result = fee(amount)
        print("Госпошлина:", result)
        elif choice == 2:
        hours = int(input("Количество часов: "))
        client = input("Тип клиента (студент/компания): ")
        result = consult(hours, client)
        print("Стоимость консультации:", result)
    elif choice == 3:
        speed = int(input("Скорость: "))
        limit = int(input("Ограничение скорости: "))
        result = fine(speed, limit)
        print("Штраф:", result)
    elif choice == 4:
        hours = int(input("Количество часов: "))
        day = input("День недели: ")
        result = meeting_room(hours, day)
        print("Стоимость аренды переговорной: ", result)
    else:
        print("Неверный выбор")
except ValueError:
    print("Ошибка; введите число")