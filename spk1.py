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
    f"{'Kinerja':^12}"
    f"{'Tanggung Jawab':^18}"
    f"{'Kerja Sama':^13}"
    f"{'Nilai Akhir':^13}"
    f"{'Rank':^5}"
)
print("-" * 90)
for data in karyawan:
    print(
        f"{data['nama']:^12}"
        f"{data['disiplin']:^12}"
        f"{data['kinerja']:^12}"
        f"{data['tanggung_jawab']:^18}"
        f"{data['kerja_sama']:^13}"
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
