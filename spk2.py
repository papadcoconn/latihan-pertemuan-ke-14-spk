#sistem pengambilan keputusan untuk memilih karyawan terbaik (Abdulzidan Tsabit Aqdam)
#1. data karyawan
karyawan = [
    {"nama": "Citra", "disiplin": 99, "kerja_sama": 76,
     "motivasi": 80, "tanggung_jawab": 99, "spritual": 97},
    {"nama": "Eka", "disiplin": 87, "kerja_sama": 88,
     "motivasi": 52, "tanggung_jawab": 78, "spritual": 23},
    {"nama": "Andi", "disiplin": 90, "kerja_sama": 89,
     "motivasi": 96, "tanggung_jawab": 98, "spritual": 97},
    {"nama": "Budi", "disiplin": 60, "kerja_sama": 50,
     "motivasi": 87, "tanggung_jawab": 94, "spritual": 98},
    {"nama": "Dedi", "disiplin": 30, "kerja_sama": 98,
     "motivasi": 93, "tanggung_jawab": 87, "spritual": 94}
]
# 2. MENENTUKAN BOBOT KRITERIA
bobot = {
    "disiplin": 0.25,
    "kerja_sama": 0.10,
    "motivasi": 0.05,
    "tanggung_jawab": 0.35,
    "spritual": 0.15
}
# 3. MENGHITUNG NILAI AKHIR
for data in karyawan:

    nilai_akhir = (
        data["disiplin"] * bobot["disiplin"] +
        data["kerja_sama"] * bobot["kerja_sama"] +
        data["motivasi"] * bobot["motivasi"] +
        data["tanggung_jawab"] * bobot["tanggung_jawab"] +
        data["spritual"] * bobot["spritual"]
    )

    data["nilai_akhir"] = nilai_akhir

# 4. MENGURUTKAN BERDASARKAN NILAI TERTINGGI
karyawan.sort(
    key=lambda x: x["nilai_akhir"],
    reverse=True
)
# 5. MENENTUKAN PERINGKAT
for nomor, data in enumerate(karyawan, start=1):
    data["peringkat"] = nomor
# 6. MENAMPILKAN HASIL
print("=" * 90)
print("        HASIL PEMILIHAN KARYAWAN TERBAIK")
print("=" * 90)
print(
    f"{'Nama':^12}"
    f"{'Disiplin':^12}"
    f"{'kerja sama':^12}"
    f"{'Motivasi':^12}"
    f"{'Tanggung Jawab':^18}"
    f"{'Spritual':^13}"
    f"{'Nilai Akhir':^13}"
    f"{'Rank':^5}"
)
print("-" * 90)
for data in karyawan:
    print(
        f"{data['nama']:^12}"
        f"{data['disiplin']:^12}"
        f"{data['kerja_sama']:^12}"
        f"{data['motivasi']:^12}"
        f"{data['tanggung_jawab']:^18}"
        f"{data['spritual']:^13}"
        f"{data['nilai_akhir']:^13.2f}"
        f"{data['peringkat']:^5}"
    )
print("=" * 90)
# 7. MENAMPILKAN KARYAWAN TERBAIK
terbaik = karyawan[0]
print("\nKARYAWAN TERBAIK:")
print("Nama        :", terbaik["nama"])
print("Nilai Akhir :", terbaik["nilai_akhir"])
print("Peringkat   :", terbaik["peringkat"])
