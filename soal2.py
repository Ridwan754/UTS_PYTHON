setoran1 = int(input("Masukkan setoran pertama: "))
setoran2 = int(input("Masukkan setoran kedua: "))
setoran3 = int(input("Masukkan setoran ketiga: "))

total = setoran1 + setoran2 + setoran3

if setoran1 <= 0 or setoran2 <= 0 or setoran3 <= 0:
    print("Input tidak valid!")
elif total < 300000:
    print("Kategori: Rendah")
elif 300000 <= total < 600000:
    print("Kategori: Sedang")
else:
    print("Kategori: Tinggi")

print(f"Total setoran: Rp{total:,}")
