while True:
    bulan = int(input("Masukkan bulan (1-12): "))
    tahun = int(input("Masukkan tahun: "))

    if (tahun % 400 == 0) or (tahun % 4 == 0 and tahun % 100 != 0):
        kabisat = True
    else:
        kabisat = False

    if bulan == 1 or bulan == 3 or bulan == 5 or bulan == 7 or bulan == 8 or bulan == 10 or bulan == 12:
        hari = 31
    elif bulan == 4 or bulan == 6 or bulan == 9 or bulan == 11:
        hari = 30
    elif bulan == 2:
        if kabisat:
            hari = 29
        else:
            hari = 28
    else:
        print("Bulan tidak valid! Coba lagi.\n")
        continue

    print("Jumlah hari pada bulan", bulan, "tahun", tahun, "adalah", hari, "hari.\n")

    ulang = input("Hitung lagi? (y/n): ").lower()
    if ulang != "y":
        break
