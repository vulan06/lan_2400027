n = int(input("Nhap so nguyen N: "))

if n < 2:
    la_nt = False
else:
    la_nt = True
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            la_nt = False
            break

if la_nt:
    print(f"{n} la so nguyen to")
else:
    print(f"{n} khong phai la so nguyen to")
