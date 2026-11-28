while True :
    days = int(input("Дней просрочки(0 выход): "))
    if days == 0:
        break
    print("Пеня:", days * 500000 * 0.001)
print("До свидания")