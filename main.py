while True:
    print("\n1. Faktorial | 2. Fibonachchi | 0. Chiqish")
    amal = input("Tanlang: ")

    if amal == "0":
        break

    n = int(input("Son kiriting: "))
    sikl = input("Sikl (1 - for, 2 - while): ")

    if amal == "1":
        natija = 1
        if sikl == "1":
            for i in range(1, n + 1):
                natija *= i
        else:
            i = 1
            while i <= n:
                natija *= i
                i += 1
        print(f"{n}! = {natija}")

    elif amal == "2":
        a, b = 0, 1
        if sikl == "1":
            for _ in range(n):
                print(a, end=" ")
                a, b = b, a + b
        else:
            i = 0
            while i < n:
                print(a, end=" ")
                a, b = b, a + b
                i += 1
        print()
