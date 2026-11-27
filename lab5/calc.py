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