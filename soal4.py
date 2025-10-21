# Soal 4 - Data Jadwal dengan List/Dict
# By Muhammad Ridwan Martana Putra

# Data jadwal kuliah disimpan dalam bentuk list of dict
jadwal = [
    {"hari": "Senin", "mata_kuliah": "Algoritma & Pemrograman", "waktu": "08.00 - 09.40"},
    {"hari": "Selasa", "mata_kuliah": "Basis Data", "waktu": "09.40 - 11.20"},
    {"hari": "Rabu", "mata_kuliah": "Jaringan Komputer", "waktu": "10.00 - 11.40"},
    {"hari": "Kamis", "mata_kuliah": "Pemrograman Web", "waktu": "13.00 - 14.40"},
    {"hari": "Jumat", "mata_kuliah": "Kecerdasan Buatan", "waktu": "08.00 - 09.40"}
]

def jadwal_hari(hari):
    """
    Mencari jadwal berdasarkan nama hari.
    Pencarian dilakukan dengan mengecek satu per satu isi list jadwal.
    """
    for data in jadwal:
        if data["hari"].lower() == hari.lower():
            return f"{data['hari']}: {data['mata_kuliah']} ({data['waktu']})"
    return "Jadwal tidak ditemukan."

# --- Program utama ---
print(jadwal_hari.__doc__)
print("=== Pencarian Jadwal Kuliah ===")
hari_input = input("Masukkan nama hari: ")
hasil = jadwal_hari(hari_input)
print(hasil)
