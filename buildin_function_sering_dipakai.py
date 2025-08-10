# BUILT-IN FUNCTION YANG PALING SERING DIPAKAI DI PYTHON
# Penjelasan lengkap dengan contoh praktis untuk pemula

"""
Built-in function adalah fungsi bawaan Python yang sudah tersedia 
tanpa perlu import. Berikut adalah yang paling sering digunakan
dalam pemrograman sehari-hari.
"""

# ===========================
# 1. PRINT() - Menampilkan Output
# ===========================
print("=== 1. PRINT() ===")
print("Halo Dunia!")  # Menampilkan teks
print(123, 456)       # Menampilkan beberapa nilai
print("Nama:", "Andi", "Umur:", 20)  # Menampilkan dengan label

# Print dengan separator dan ending
print("A", "B", "C", sep="-")  # Output: A-B-C
print("Baris 1", end=" | ")    # Tidak ganti baris
print("Baris 2")               # Output: Baris 1 | Baris 2

# f-string formatting (cara modern)
nama = "Indra"
umur = 25
print(f"Nama saya {nama}, umur {umur} tahun")


# ===========================
# 2. LEN() - Menghitung Panjang
# ===========================
print("\n=== 2. LEN() ===")
# Bisa untuk string, list, tuple, dict, set
teks = "Python"
daftar = [1, 2, 3, 4, 5]
data = {"nama": "Andi", "umur": 20}

print(f"Panjang '{teks}': {len(teks)} karakter")
print(f"Panjang list: {len(daftar)} elemen")
print(f"Panjang dict: {len(data)} pasangan key-value")

# Praktis untuk validasi
password = input("Masukkan password (min 8 karakter): ")
if len(password) >= 8:
    print("Password valid!")
else:
    print(f"Password terlalu pendek! Kurang {8 - len(password)} karakter")


# ===========================
# 3. TYPE() dan ISINSTANCE() - Mengecek Tipe Data
# ===========================
print("\n=== 3. TYPE() dan ISINSTANCE() ===")
nilai = 42
print(f"Tipe dari {nilai}: {type(nilai)}")
print(f"Tipe lengkap: {type(nilai).__name__}")

# isinstance() lebih direkomendasikan untuk pengecekan
data_list = [1, "hello", 3.14, True, [1, 2]]

for item in data_list:
    if isinstance(item, int):
        print(f"{item} adalah integer")
    elif isinstance(item, str):
        print(f"'{item}' adalah string")
    elif isinstance(item, float):
        print(f"{item} adalah float")
    elif isinstance(item, bool):
        print(f"{item} adalah boolean")
    elif isinstance(item, list):
        print(f"{item} adalah list")


# ===========================
# 4. INPUT() - Menerima Input User
# ===========================
print("\n=== 4. INPUT() ===")
# Input selalu mengembalikan string
nama_user = input("Siapa nama Anda? ")
print(f"Halo, {nama_user}!")

# Konversi tipe data untuk angka
try:
    umur_user = int(input("Berapa umur Anda? "))
    tahun_lahir = 2025 - umur_user
    print(f"Anda lahir sekitar tahun {tahun_lahir}")
except ValueError:
    print("Mohon masukkan angka yang valid!")

# Input dengan validasi
while True:
    pilihan = input("Pilih (a/b/c): ").lower()
    if pilihan in ['a', 'b', 'c']:
        print(f"Anda memilih: {pilihan}")
        break
    else:
        print("Pilihan tidak valid! Coba lagi.")


# ===========================
# 5. RANGE() - Membuat Urutan Angka
# ===========================
print("\n=== 5. RANGE() ===")
# range(stop)
print("range(5):", list(range(5)))  # [0, 1, 2, 3, 4]

# range(start, stop)
print("range(2, 8):", list(range(2, 8)))  # [2, 3, 4, 5, 6, 7]

# range(start, stop, step)
print("range(0, 10, 2):", list(range(0, 10, 2)))  # [0, 2, 4, 6, 8]
print("range(10, 0, -1):", list(range(10, 0, -1)))  # [10, 9, 8, ..., 1]

# Penggunaan umum dalam loop
print("Countdown:")
for i in range(5, 0, -1):
    print(f"{i}...")
print("Start!")

# Membuat list dengan range
genap = list(range(0, 21, 2))  # Angka genap 0-20
print(f"Angka genap 0-20: {genap}")


# ===========================
# 6. MAX(), MIN(), SUM() - Operasi Matematis
# ===========================
print("\n=== 6. MAX(), MIN(), SUM() ===")
angka = [5, 2, 8, 1, 9, 3]

print(f"Data: {angka}")
print(f"Nilai maksimum: {max(angka)}")
print(f"Nilai minimum: {min(angka)}")
print(f"Jumlah total: {sum(angka)}")
print(f"Rata-rata: {sum(angka) / len(angka):.2f}")

# Bisa untuk string juga
nama_list = ["Andi", "Budi", "Cici", "Dedi"]
print(f"Nama terpanjang: {max(nama_list, key=len)}")
print(f"Nama terpendek: {min(nama_list, key=len)}")
print(f"Nama terakhir alfabetis: {max(nama_list)}")

# Dengan multiple arguments
print(f"Max dari beberapa nilai: {max(10, 5, 8, 12, 3)}")


# ===========================
# 7. SORTED() - Mengurutkan Data
# ===========================
print("\n=== 7. SORTED() ===")
angka_acak = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"Data asli: {angka_acak}")
print(f"Diurutkan: {sorted(angka_acak)}")
print(f"Diurutkan terbalik: {sorted(angka_acak, reverse=True)}")

# Mengurutkan string
buah = ["apel", "jeruk", "pisang", "anggur"]
print(f"Buah alfabetis: {sorted(buah)}")
print(f"Buah berdasarkan panjang: {sorted(buah, key=len)}")

# Mengurutkan data kompleks
siswa = [
    {"nama": "Andi", "nilai": 85},
    {"nama": "Budi", "nilai": 92},
    {"nama": "Cici", "nilai": 78}
]
siswa_by_nilai = sorted(siswa, key=lambda x: x["nilai"], reverse=True)
print("Siswa berdasarkan nilai:")
for s in siswa_by_nilai:
    print(f"  {s['nama']}: {s['nilai']}")


# ===========================
# 8. ENUMERATE() - Loop dengan Index
# ===========================
print("\n=== 8. ENUMERATE() ===")
makanan = ["nasi", "ayam", "sayur", "buah"]

print("Dengan enumerate:")
for index, item in enumerate(makanan):
    print(f"{index + 1}. {item}")

print("\nDengan custom start:")
for index, item in enumerate(makanan, start=1):
    print(f"Menu {index}: {item}")

# Berguna untuk mendapatkan posisi elemen
cari_item = "sayur"
for index, item in enumerate(makanan):
    if item == cari_item:
        print(f"'{cari_item}' ditemukan di posisi {index}")
        break


# ===========================
# 9. ZIP() - Menggabungkan Iterables
# ===========================
print("\n=== 9. ZIP() ===")
nama = ["Andi", "Budi", "Cici"]
nilai = [85, 90, 78]
kelas = ["A", "B", "A"]

print("Menggabungkan data siswa:")
for n, nil, kel in zip(nama, nilai, kelas):
    print(f"{n}: nilai {nil}, kelas {kel}")

# Membuat dictionary dari dua list
data_siswa = dict(zip(nama, nilai))
print(f"Dictionary siswa: {data_siswa}")

# Memisahkan data yang sudah digabung
gabungan = [(1, 'a'), (2, 'b'), (3, 'c')]
angka, huruf = zip(*gabungan)
print(f"Angka: {angka}, Huruf: {huruf}")


# ===========================
# 10. MAP() dan FILTER() - Functional Programming
# ===========================
print("\n=== 10. MAP() dan FILTER() ===")

# MAP: Menerapkan fungsi ke setiap elemen
angka = [1, 2, 3, 4, 5]
kuadrat = list(map(lambda x: x**2, angka))
print(f"Angka: {angka}")
print(f"Kuadrat: {kuadrat}")

# Mengubah string ke uppercase
kata = ["hello", "world", "python"]
kata_besar = list(map(str.upper, kata))
print(f"Kata besar: {kata_besar}")

# FILTER: Menyaring elemen berdasarkan kondisi
angka_besar = [1, 5, 8, 12, 3, 18, 7]
genap_filter = list(filter(lambda x: x % 2 == 0, angka_besar))
besar_dari_5 = list(filter(lambda x: x > 5, angka_besar))

print(f"Angka asli: {angka_besar}")
print(f"Yang genap: {genap_filter}")
print(f"Yang > 5: {besar_dari_5}")


# ===========================
# 11. ANY() dan ALL() - Pengecekan Boolean
# ===========================
print("\n=== 11. ANY() dan ALL() ===")

# ANY: True jika minimal satu elemen True
kondisi1 = [False, False, True, False]
kondisi2 = [False, False, False]
print(f"any({kondisi1}): {any(kondisi1)}")  # True
print(f"any({kondisi2}): {any(kondisi2)}")  # False

# ALL: True jika semua elemen True
kondisi3 = [True, True, True]
kondisi4 = [True, True, False]
print(f"all({kondisi3}): {all(kondisi3)}")  # True
print(f"all({kondisi4}): {all(kondisi4)}")  # False

# Contoh praktis: validasi form
form_data = {
    "nama": "Andi",
    "email": "andi@email.com",
    "password": "123456",
    "konfirmasi": "123456"
}

# Cek apakah semua field terisi
semua_terisi = all(value.strip() for value in form_data.values())
print(f"Semua field terisi: {semua_terisi}")

# Cek apakah ada field yang kosong
ada_kosong = any(not value.strip() for value in form_data.values())
print(f"Ada field kosong: {ada_kosong}")


# ===========================
# 12. ROUND() - Pembulatan Angka
# ===========================
print("\n=== 12. ROUND() ===")
pi = 3.14159265359

print(f"Pi asli: {pi}")
print(f"Pi dibulatkan: {round(pi)}")
print(f"Pi 2 desimal: {round(pi, 2)}")
print(f"Pi 4 desimal: {round(pi, 4)}")

# Pembulatan ke puluhan, ratusan
angka_besar = 1234.5678
print(f"Ke puluhan: {round(angka_besar, -1)}")  # 1230.0
print(f"Ke ratusan: {round(angka_besar, -2)}")  # 1200.0

# Contoh untuk menghitung rata-rata
nilai_siswa = [85, 92, 78, 88, 95]
rata_rata = sum(nilai_siswa) / len(nilai_siswa)
print(f"Rata-rata: {round(rata_rata, 2)}")


# ===========================
# 13. ABS() - Nilai Absolut
# ===========================
print("\n=== 13. ABS() ===")
print(f"abs(-10): {abs(-10)}")        # 10
print(f"abs(10): {abs(10)}")          # 10
print(f"abs(-3.14): {abs(-3.14)}")    # 3.14

# Contoh praktis: menghitung selisih
suhu_hari_ini = 25
suhu_kemarin = 22
selisih = abs(suhu_hari_ini - suhu_kemarin)
print(f"Selisih suhu: {selisih}°C")

# Mencari nilai terdekat
target = 50
pilihan = [45, 52, 48, 55, 42]
terdekat = min(pilihan, key=lambda x: abs(x - target))
print(f"Nilai terdekat dengan {target}: {terdekat}")


# ===========================
# 14. STR(), INT(), FLOAT() - Konversi Tipe Data
# ===========================
print("\n=== 14. KONVERSI TIPE DATA ===")

# String ke angka
teks_angka = "123"
angka_int = int(teks_angka)
print(f"'{teks_angka}' -> {angka_int} (tipe: {type(angka_int).__name__})")

teks_desimal = "3.14"
angka_float = float(teks_desimal)
print(f"'{teks_desimal}' -> {angka_float} (tipe: {type(angka_float).__name__})")

# Angka ke string
umur = 25
teks_umur = str(umur)
print(f"{umur} -> '{teks_umur}' (tipe: {type(teks_umur).__name__})")

# Konversi dengan error handling
def safe_convert(value, target_type):
    try:
        return target_type(value)
    except ValueError:
        print(f"Tidak bisa mengkonversi '{value}' ke {target_type.__name__}")
        return None

print(f"Konversi 'abc' ke int: {safe_convert('abc', int)}")
print(f"Konversi '123' ke int: {safe_convert('123', int)}")


# ===========================
# KESIMPULAN
# ===========================
print("\n" + "="*50)
print("BUILT-IN FUNCTION YANG WAJIB DIKUASAI:")
print("="*50)

fungsi_penting = {
    "print()": "Menampilkan output",
    "len()": "Menghitung panjang",
    "type(), isinstance()": "Mengecek tipe data",
    "input()": "Menerima input user",
    "range()": "Membuat urutan angka",
    "max(), min(), sum()": "Operasi matematis",
    "sorted()": "Mengurutkan data",
    "enumerate()": "Loop dengan index",
    "zip()": "Menggabungkan data",
    "map(), filter()": "Functional programming",
    "any(), all()": "Pengecekan boolean",
    "round()": "Pembulatan",
    "abs()": "Nilai absolut",
    "str(), int(), float()": "Konversi tipe data"
}

for fungsi, keterangan in fungsi_penting.items():
    print(f"• {fungsi:<20}: {keterangan}")

print("\nTips:")
print("- Pelajari satu per satu dengan praktek langsung")
print("- Gabungkan beberapa fungsi untuk solusi yang lebih elegant") 
print("- Gunakan help(nama_fungsi) untuk dokumentasi lengkap")
print("- Praktik dengan data real untuk memahami use case")

print("\nSelamat belajar! 🐍")