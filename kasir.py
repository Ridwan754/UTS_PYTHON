# kasir.py
# Program sederhana kasir swalayan

def hitung_total(harga, jumlah, pajak=0.1):
    """Menghitung total harga dengan pajak."""
    total = harga * jumlah
    total += total * pajak
    return total

def main():
    print("=== Program Kasir Sederhana ===")
    nama = input("Masukkan nama barang: ")
    harga = float(input("Masukkan harga barang: "))
    jumlah = int(input("Masukkan jumlah barang: "))

    total = hitung_total(harga, jumlah)

    print(f"\nNama barang : {nama}")
    print(f"Total bayar : Rp{total:,.2f}")
    print("Terima kasih sudah berbelanja di SAMI LARIZ POLOKARTO!")

if __name__ == "__main__":
    main()

