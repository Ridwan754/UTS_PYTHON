# Soal 3 - Fungsi & Parameter Bawaan (Versi Input Manual)
# By Muhammad Ridwan Martana Putra

def hitung_ongkir(berat_kg, kota, asuransi=False):
    """
    Menghitung total biaya ongkir berdasarkan kota, berat barang, dan pilihan asuransi.
    """
    # Tarif dasar untuk beberapa kota
    tarif_dasar = {
        "Jakarta": 10000,
        "Surabaya": 12000,
        "Bandung": 11000,
        "Yogyakarta": 9000
    }

    if kota in tarif_dasar:
        total = tarif_dasar[kota] + (2000 * berat_kg)
        if asuransi:
            total += 3000
        return total
    else:
        return None  # jika kota tidak ditemukan


# --- Bagian Input dari Pengguna ---
print("=== Program Hitung Ongkir RapidSend ===")

# Input berat
try:
    berat = float(input("Masukkan berat barang (kg): "))
    if berat <= 0:
        print("Berat tidak valid!")
        exit()
except ValueError:
    print("Input berat harus berupa angka!")
    exit()

# Input kota
kota = input("Masukkan kota tujuan (Jakarta/Surabaya/Bandung/Yogyakarta): ").title()

# Input asuransi
pilihan_asuransi = input("Apakah ingin menggunakan asuransi? (ya/tidak): ").lower()
asuransi = True if pilihan_asuransi == "ya" else False

# Hitung ongkir
hasil = hitung_ongkir(berat, kota, asuransi)

# --- Tampilkan Hasil ---
if hasil:
    print("\n=== Rincian Ongkir ===")
    print(f"Kota Tujuan     : {kota}")
    print(f"Berat Barang    : {berat} kg")
    print(f"Asuransi        : {'Ya' if asuransi else 'Tidak'}")
    print(f"Total Ongkir    : Rp {hasil:,}")
else:
    print("Kota tidak terdaftar dalam layanan RapidSend.")
