# Python Cheat Sheet - Sintaks Dasar Python
# Oleh: Indra (untuk belajar mandiri)

# ===========================
# 1. VARIABEL DAN TIPE DATA
# ===========================

# Membuat variabel (tidak perlu deklarasi tipe)
nama = "Indra"              # String (teks)
umur = 25                   # Integer (bilangan bulat)
tinggi = 175.5              # Float (bilangan desimal)
is_student = True           # Boolean (True/False)

# Tipe data koleksi
daftar_hobi = ["coding", "gaming", "reading"]  # List (daftar)
koordinat = (10, 20)                           # Tuple (tidak bisa diubah)
data_siswa = {"nama": "Andi", "umur": 20}      # Dictionary (kamus)
angka_unik = {1, 2, 3, 4, 5}                  # Set (himpunan nilai unik)

# Mengecek tipe data
print(type(nama))           # <class 'str'>
print(isinstance(umur, int))  # True

# ===========================
# 2. INPUT DAN OUTPUT
# ===========================

# Menampilkan output
print("Halo Dunia!")
print(f"Nama saya {nama}, umur {umur} tahun")  # f-string (format string)
print("Nilai:", 100, "Grade:", "A")             # Multiple values

# Menerima input dari user
# nama_user = input("Masukkan nama Anda: ")
# umur_user = int(input("Masukkan umur Anda: "))  # Konversi ke integer

# ===========================
# 3. OPERATOR
# ===========================

# Operator aritmatika
a = 10
b = 3
print(a + b)    # Penjumlahan: 13
print(a - b)    # Pengurangan: 7
print(a * b)    # Perkalian: 30
print(a / b)    # Pembagian: 3.333...
print(a // b)   # Pembagian bulat: 3
print(a % b)    # Modulus (sisa bagi): 1
print(a ** b)   # Pangkat: 1000

# Operator perbandingan
print(a > b)    # Lebih besar: True
print(a < b)    # Lebih kecil: False
print(a == b)   # Sama dengan: False
print(a != b)   # Tidak sama dengan: True
print(a >= b)   # Lebih besar sama dengan: True
print(a <= b)   # Lebih kecil sama dengan: False

# Operator logika
x = True
y = False
print(x and y)  # Dan: False
print(x or y)   # Atau: True
print(not x)    # Tidak: False

# ===========================
# 4. KONDISI (IF-ELIF-ELSE)
# ===========================

nilai = 85

if nilai >= 90:
    print("Grade A")
elif nilai >= 80:
    print("Grade B")        # Ini yang akan dijalankan
elif nilai >= 70:
    print("Grade C")
else:
    print("Grade D")

# Kondisi dalam satu baris (ternary operator)
status = "Lulus" if nilai >= 70 else "Tidak Lulus"
print(status)

# ===========================
# 5. PERULANGAN (LOOPS)
# ===========================

# For loop - untuk iterasi yang sudah diketahui
print("For loop dengan range:")
for i in range(5):          # 0, 1, 2, 3, 4
    print(f"Angka: {i}")

print("For loop dengan list:")
buah = ["apel", "jeruk", "pisang"]
for item in buah:
    print(f"Buah: {item}")

print("For loop dengan enumerate (dapat index):")
for index, item in enumerate(buah):
    print(f"Index {index}: {item}")

# While loop - untuk iterasi yang belum diketahui
print("While loop:")
counter = 0
while counter < 3:
    print(f"Counter: {counter}")
    counter += 1            # Sama dengan counter = counter + 1

# Loop control
print("Loop dengan break dan continue:")
for i in range(10):
    if i == 3:
        continue            # Lewati iterasi ini
    if i == 7:
        break              # Keluar dari loop
    print(i)

# ===========================
# 6. FUNGSI (FUNCTIONS)
# ===========================

# Fungsi sederhana
def sapa():
    print("Halo dari fungsi!")

sapa()  # Memanggil fungsi

# Fungsi dengan parameter
def sapa_nama(nama):
    print(f"Halo, {nama}!")

sapa_nama("Indra")

# Fungsi dengan return value
def tambah(a, b):
    return a + b

hasil = tambah(5, 3)
print(f"Hasil: {hasil}")

# Fungsi dengan parameter default
def sapa_formal(nama, gelar="Bapak/Ibu"):
    return f"{gelar} {nama}"

print(sapa_formal("Indra"))
print(sapa_formal("Sari", "Dr."))

# Fungsi dengan multiple return
def operasi_dasar(a, b):
    return a + b, a - b, a * b

tambah_hasil, kurang_hasil, kali_hasil = operasi_dasar(10, 5)

# Lambda function (fungsi anonim)
kuadrat = lambda x: x ** 2
print(kuadrat(5))  # 25

# ===========================
# 7. LIST OPERATIONS
# ===========================

angka = [1, 2, 3, 4, 5]

# Menambah elemen
angka.append(6)             # Tambah di akhir
angka.insert(0, 0)          # Tambah di index tertentu
print(angka)

# Mengakses elemen
print(angka[0])             # Elemen pertama
print(angka[-1])            # Elemen terakhir
print(angka[1:4])           # Slicing: index 1-3

# Mengubah elemen
angka[0] = 10
print(angka)

# Menghapus elemen
angka.remove(10)            # Hapus berdasarkan nilai
del angka[0]                # Hapus berdasarkan index
popped = angka.pop()        # Hapus dan return elemen terakhir

# List comprehension (cara singkat membuat list)
kuadrat_angka = [x**2 for x in range(5)]
print(kuadrat_angka)        # [0, 1, 4, 9, 16]

genap = [x for x in range(10) if x % 2 == 0]
print(genap)                # [0, 2, 4, 6, 8]

# ===========================
# 8. DICTIONARY OPERATIONS
# ===========================

siswa = {
    "nama": "Andi",
    "umur": 20,
    "jurusan": "Informatika"
}

# Mengakses nilai
print(siswa["nama"])
print(siswa.get("umur"))    # Lebih aman, return None jika key tidak ada

# Menambah/mengubah nilai
siswa["nilai"] = 85
siswa["umur"] = 21

# Menghapus key
del siswa["jurusan"]
# atau
# siswa.pop("jurusan")

# Iterasi dictionary
for key in siswa:
    print(f"{key}: {siswa[key]}")

for key, value in siswa.items():
    print(f"{key}: {value}")

# ===========================
# 9. STRING OPERATIONS
# ===========================

text = "  Belajar Python Itu Menyenangkan  "

# String methods
print(text.strip())         # Hapus spasi di awal dan akhir
print(text.lower())         # Huruf kecil
print(text.upper())         # Huruf besar
print(text.title())         # Huruf Kapital Di Awal Kata
print(text.replace("Python", "Programming"))

# String formatting
nama = "Indra"
umur = 25
print("Nama: {}, Umur: {}".format(nama, umur))
print(f"Nama: {nama}, Umur: {umur}")  # f-string (recommended)

# String splitting dan joining
kalimat = "apel,jeruk,pisang"
buah_list = kalimat.split(",")
print(buah_list)
kalimat_baru = " - ".join(buah_list)
print(kalimat_baru)

# ===========================
# 10. ERROR HANDLING
# ===========================

try:
    angka = int(input("Masukkan angka: "))
    hasil = 10 / angka
    print(f"Hasil: {hasil}")
except ValueError:
    print("Error: Input bukan angka!")
except ZeroDivisionError:
    print("Error: Tidak bisa dibagi dengan nol!")
except Exception as e:
    print(f"Error tidak terduga: {e}")
else:
    print("Kode berhasil dijalankan tanpa error")
finally:
    print("Block ini selalu dijalankan")

# ===========================
# 11. FILE OPERATIONS
# ===========================

# Menulis file
with open("contoh.txt", "w") as file:
    file.write("Halo, ini adalah file dari Python!\n")
    file.write("Baris kedua\n")

# Membaca file
try:
    with open("contoh.txt", "r") as file:
        content = file.read()
        print("Isi file:")
        print(content)
except FileNotFoundError:
    print("File tidak ditemukan!")

# ===========================
# 12. CLASSES DAN OBJECTS
# ===========================

class Mahasiswa:
    # Constructor
    def __init__(self, nama, nim, jurusan):
        self.nama = nama        # Attribute
        self.nim = nim
        self.jurusan = jurusan
        self.nilai = []
    
    # Method
    def tambah_nilai(self, nilai):
        self.nilai.append(nilai)
    
    def hitung_rata_rata(self):
        if self.nilai:
            return sum(self.nilai) / len(self.nilai)
        return 0
    
    def info(self):
        return f"Nama: {self.nama}, NIM: {self.nim}, Jurusan: {self.jurusan}"

# Membuat object
mahasiswa1 = Mahasiswa("Andi", "123456", "Informatika")
mahasiswa1.tambah_nilai(85)
mahasiswa1.tambah_nilai(90)

print(mahasiswa1.info())
print(f"Rata-rata: {mahasiswa1.hitung_rata_rata()}")

# ===========================
# 13. MODULES DAN IMPORTS
# ===========================

import math                 # Import seluruh module
from datetime import datetime  # Import fungsi tertentu
import random as rnd        # Import dengan alias

# Menggunakan module
print(math.pi)
print(math.sqrt(16))
print(datetime.now())
print(rnd.randint(1, 10))

# ===========================
# 14. USEFUL BUILT-IN FUNCTIONS
# ===========================

numbers = [1, 5, 3, 9, 2]

print(len(numbers))         # Panjang: 5
print(max(numbers))         # Maksimum: 9
print(min(numbers))         # Minimum: 1
print(sum(numbers))         # Jumlah: 20
print(sorted(numbers))      # Sorted: [1, 2, 3, 5, 9]

# Map, filter, zip
kuadrat = list(map(lambda x: x**2, numbers))
genap = list(filter(lambda x: x % 2 == 0, numbers))
nama_nilai = list(zip(["Andi", "Budi", "Cici"], [85, 90, 78]))

print(f"Kuadrat: {kuadrat}")
print(f"Genap: {genap}")
print(f"Nama-Nilai: {nama_nilai}")

# ===========================
# 15. TIPS DAN TRICKS
# ===========================

# Multiple assignment
a, b, c = 1, 2, 3
a, b = b, a             # Swap values

# List unpacking
first, *middle, last = [1, 2, 3, 4, 5]
print(f"First: {first}, Middle: {middle}, Last: {last}")

# Dictionary merge (Python 3.9+)
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}
merged = dict1 | dict2  # atau {**dict1, **dict2}

# Walrus operator (Python 3.8+)
# if (n := len(nama)) > 3:
#     print(f"Nama terlalu panjang: {n} karakter")

print("\n=== CHEAT SHEET SELESAI ===")
print("Selamat belajar Python! 🐍")