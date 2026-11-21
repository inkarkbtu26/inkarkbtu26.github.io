def rent(days):
    if days >=7:
        return days*4000
    else:
        return days*5000
a=int(input())
print(rent(a))