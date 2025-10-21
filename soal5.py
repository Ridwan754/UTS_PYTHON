import os
import csv
import json
import logging

# =====================================================
# 1. Pastikan folder data sudah ada
# =====================================================
os.makedirs('data', exist_ok=True)

# =====================================================
# 2. Konfigurasi Logging
# =====================================================
logging.basicConfig(
    filename='data/logs.txt',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

logging.info("Program dimulai...")

# =====================================================
# 3. Fungsi menulis data CSV
# =====================================================
try:
    csv_path = 'data/presensi.csv'
    with open(csv_path, mode='w', newline='') as file:
        writer = csv.writer(file)
        # Header
        writer.writerow(['nim', 'nama', 'hadir_uts'])
        # 3 baris data contoh
        writer.writerow(['230103144', 'Muhammad Ridwan Martana Putra', 1])
        writer.writerow(['230103145', 'Sinta Ayu Lestari', 0])
        writer.writerow(['230103146', 'Dimas Nugroho', 1])
    logging.info("Data CSV berhasil ditulis.")
except Exception as e:
    logging.error(f"Gagal menulis CSV: {e}")
    print("Terjadi kesalahan saat menulis file CSV.")

# =====================================================
# 4. Fungsi membaca CSV dan menghitung hasil
# =====================================================
try:
    total = 0
    hadir = 0
    with open(csv_path, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            total += 1
            if row['hadir_uts'] == '1':
                hadir += 1
    persen = (hadir / total * 100) if total > 0 else 0

    hasil = {
        'total_mahasiswa': total,
        'hadir': hadir,
        'persentase_hadir': f"{persen:.2f}%"
    }

    # =====================================================
    # 5. Simpan hasil ke JSON
    # =====================================================
    json_path = 'data/ringkasan.json'
    with open(json_path, mode='w') as json_file:
        json.dump(hasil, json_file, indent=4)
    logging.info("Data hasil ringkasan berhasil disimpan ke JSON.")

    # =====================================================
    # 6. Tampilkan hasil di terminal
    # =====================================================
    print("=== RINGKASAN KEHADIRAN UTS ===")
    print(f"Total Mahasiswa : {total}")
    print(f"Hadir           : {hadir}")
    print(f"Persentase      : {persen:.2f}%")

except Exception as e:
    logging.error(f"Gagal membaca CSV atau menyimpan JSON: {e}")
    print("Terjadi kesalahan saat membaca file atau menyimpan JSON.")

logging.info("Program selesai dijalankan.")
