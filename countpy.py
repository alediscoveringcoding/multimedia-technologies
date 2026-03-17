count = 0

while count < 5:
    num = int(input("Introduceti un numar intre 1 si 100? "))
    if (num < 0) or (num > 100):
        print("Ati introdus un numar invalid")
        break
    else:
        count += 1
        print("Numar corect!")