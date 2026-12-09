while True:
    s = input("Nhap so nguyen duong N: ")
    if s.isdigit() and int(s) > 0:
        n = int(s)
        break
    print("Khong hop le, nhap lai!")

tong = 0
for i in range(1, n + 1):
    tong += i

loai = "chan" if tong % 2 == 0 else "le"
print(f"Tong tu 1 den {n} la {tong} ({loai})")
