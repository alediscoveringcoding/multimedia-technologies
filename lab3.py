raspuns = int(input("Cate zile sunt intr-un an bisect? "))
print("Raspunsul tau este:", raspuns)

if raspuns == 366:
    print("Ati raspuns corect la intrebare!")
    raspuns = input("Ce luna are o zi in plus in anul bisect? ").lower()
    if raspuns == "februarie":
        print("Ati raspuns corect!")
    else:
        print("Ati raspuns gresit! Raspunsul corect este: februarie")
else:
    print("Ati raspuns gresit la prima intrebare! Raspunsul corect este: 366")