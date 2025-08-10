# KONSEP-KONSEP PENTING DALAM PYTHON
# Panduan untuk pemula yang ingin memahami konsep dasar Python

"""
DAFTAR KONSEP YANG AKAN DIPELAJARI:
1. Dynamic Typing
2. Indentation (Indentasi)
3. Object-Oriented Programming (OOP)
4. Duck Typing
5. List Comprehension
6. Generators
7. Decorators
8. Context Managers
9. Exception Handling
10. Modules dan Packages
11. PEP 8 (Style Guide)
12. LEGB Rule (Scope)
"""

# ===========================
# 1. DYNAMIC TYPING
# ===========================
"""
Konsep: Python tidak perlu mendeklarasikan tipe data variabel secara eksplisit.
Tipe data ditentukan saat runtime berdasarkan nilai yang diberikan.
"""

print("=== 1. DYNAMIC TYPING ===")

# Variabel yang sama bisa menyimpan berbagai tipe data
x = 10          # x adalah integer
print(f"x = {x}, tipe: {type(x)}")

x = "Hello"     # Sekarang x adalah string
print(f"x = {x}, tipe: {type(x)}")

x = [1, 2, 3]   # Sekarang x adalah list
print(f"x = {x}, tipe: {type(x)}")

# Keuntungan: Fleksibel dan mudah digunakan
# Kerugian: Bisa menyebabkan error jika tidak hati-hati


# ===========================
# 2. INDENTATION (INDENTASI)
# ===========================
"""
Konsep: Python menggunakan indentasi (spasi atau tab) untuk menentukan blok kode,
bukan kurung kurawal {} seperti bahasa lain.
"""

print("\n=== 2. INDENTATION ===")

# Contoh indentasi yang benar
if True:
    print("Ini dalam blok if")
    if True:
        print("Ini dalam blok if bersarang")
    print("Masih dalam blok if luar")
print("Ini di luar blok if")

# Fungsi dengan indentasi
def contoh_fungsi():
    """Ini adalah docstring fungsi"""
    print("Ini dalam fungsi")
    for i in range(3):
        print(f"  Loop ke-{i}")
    print("Fungsi selesai")

contoh_fungsi()


# ===========================
# 3. OBJECT-ORIENTED PROGRAMMING (OOP)
# ===========================
"""
Konsep: Semua hal di Python adalah objek. OOP memungkinkan kita membuat
'blueprint' (class) untuk objek dengan atribut dan method.
"""

print("\n=== 3. OBJECT-ORIENTED PROGRAMMING ===")


class Mobil:
    """Class untuk merepresentasikan mobil"""
    
    # Class variable (dibagi semua instance)
    jumlah_roda = 4
    
    def __init__(self, merk, warna, tahun):
        """Constructor - method yang dipanggil saat objek dibuat"""
        self.merk = merk        # Instance variable
        self.warna = warna
        self.tahun = tahun
        self.kecepatan = 0
    
    def nyalakan_mesin(self):
        """Method untuk menyalakan mesin"""
        print(f"{self.merk} {self.warna} menyala!")
    
    def gas(self, tambah_kecepatan):
        """Method untuk menambah kecepatan"""
        self.kecepatan += tambah_kecepatan
        print(f"Kecepatan sekarang: {self.kecepatan} km/h")
    
    def info(self):
        """Method untuk menampilkan info mobil"""
        return f"Mobil {self.merk} {self.warna} tahun {self.tahun}"


# Membuat objek (instance) dari class
mobil1 = Mobil("Toyota", "Merah", 2020)
mobil2 = Mobil("Honda", "Biru", 2019)

print(mobil1.info())
mobil1.nyalakan_mesin()
mobil1.gas(50)

print(mobil2.info())
print(f"Semua mobil punya {Mobil.jumlah_roda} roda")


# ===========================
# 4. DUCK TYPING
# ===========================
"""
Konsep: "If it walks like a duck and quacks like a duck, then it's a duck"
Python tidak peduli tipe objek, yang penting objek tersebut punya method
yang dibutuhkan.
"""

print("\n=== 4. DUCK TYPING ===")


class Bebek:
    def suara(self):
        return "Kwek kwek!"


class Ayam:
    def suara(self):
        return "Kukuruyuk!"


class Kucing:
    def suara(self):
        return "Meow!"


def buat_suara(hewan):
    """Fungsi ini tidak peduli tipe hewan, yang penting punya method suara()"""
    return hewan.suara()


# Semua objek ini bisa digunakan dalam fungsi yang sama
hewan_list = [Bebek(), Ayam(), Kucing()]

for hewan in hewan_list:
    print(f"Hewan bersuara: {buat_suara(hewan)}")


# ===========================
# 5. LIST COMPREHENSION
# ===========================
"""
Konsep: Cara singkat dan efisien untuk membuat list baru dari list yang sudah ada
dengan menerapkan operasi atau filter tertentu.
"""

print("\n=== 5. LIST COMPREHENSION ===")

# Cara tradisional
angka = [1, 2, 3, 4, 5]
kuadrat_tradisional = []
for x in angka:
    kuadrat_tradisional.append(x ** 2)
print(f"Cara tradisional: {kuadrat_tradisional}")

# Dengan list comprehension (lebih singkat)
kuadrat_comprehension = [x ** 2 for x in angka]
print(f"List comprehension: {kuadrat_comprehension}")

# Dengan kondisi
genap_kuadrat = [x ** 2 for x in angka if x % 2 == 0]
print(f"Kuadrat angka genap: {genap_kuadrat}")

# Dengan if-else
label = ["genap" if x % 2 == 0 else "ganjil" for x in angka]
print(f"Label genap/ganjil: {label}")

# Nested list comprehension
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flatten = [item for row in matrix for item in row]
print(f"Matrix flatten: {flatten}")


# ===========================
# 6. GENERATORS
# ===========================
"""
Konsep: Generator menghasilkan nilai satu per satu (lazy evaluation) 
daripada membuat seluruh sequence sekaligus. Hemat memori untuk data besar.
"""

print("\n=== 6. GENERATORS ===")


def angka_generator(n):
    """Generator function - menggunakan yield bukan return"""
    for i in range(n):
        print(f"Menghasilkan {i}")
        yield i  # yield 'mengembalikan' nilai tapi tidak mengakhiri fungsi


# Generator tidak langsung membuat semua nilai
gen = angka_generator(5)
print(f"Generator object: {gen}")

# Nilai dihasilkan satu per satu saat dibutuhkan
print("Mengambil nilai satu per satu:")
print(next(gen))  # 0
print(next(gen))  # 1

# Atau menggunakan loop
print("Sisa nilai dalam generator:")
for nilai in gen:
    print(nilai)

# Generator expression (seperti list comprehension tapi dengan ())
kuadrat_gen = (x ** 2 for x in range(5))
print(f"Generator kuadrat: {list(kuadrat_gen)}")


# ===========================
# 7. DECORATORS
# ===========================
"""
Konsep: Decorator memungkinkan kita memodifikasi atau memperluas fungsi
tanpa mengubah kode fungsi tersebut. Menggunakan konsep "higher-order function".
"""

print("\n=== 7. DECORATORS ===")


def timer_decorator(func):
    """Decorator untuk mengukur waktu eksekusi fungsi"""
    import time
    
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Fungsi {func.__name__} selesai dalam {end - start:.4f} detik")
        return result
    
    return wrapper


def log_decorator(func):
    """Decorator untuk logging"""
    
    def wrapper(*args, **kwargs):
        print(f"Memanggil fungsi: {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Fungsi {func.__name__} selesai")
        return result
    
    return wrapper


# Menggunakan decorator dengan @ syntax
@timer_decorator
@log_decorator
def hitung_faktorial(n):
    """Menghitung faktorial dengan rekursi"""
    if n <= 1:
        return 1
    return n * hitung_faktorial(n - 1)


# Fungsi sudah 'didekorasi'
hasil = hitung_faktorial(5)
print(f"Faktorial 5 = {hasil}")


# ===========================
# 8. CONTEXT MANAGERS
# ===========================
"""
Konsep: Context manager memastikan setup dan cleanup dilakukan dengan benar,
terutama untuk resource seperti file, database connection, dll.
Menggunakan statement 'with'.
"""

print("\n=== 8. CONTEXT MANAGERS ===")

# Contoh dengan file (otomatis tertutup setelah selesai)
print("Menulis dan membaca file dengan context manager:")

with open("test_file.txt", "w") as file:
    file.write("Halo dari Python!\n")
    file.write("Ini menggunakan context manager.\n")
# File otomatis tertutup di sini

with open("test_file.txt", "r") as file:
    content = file.read()
    print("Isi file:")
    print(content)
# File otomatis tertutup di sini


# Membuat context manager sendiri
class TimerContext:
    """Custom context manager untuk mengukur waktu"""
    
    def __enter__(self):
        import time
        self.start = time.time()
        print("Timer dimulai")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        import time
        end = time.time()
        print(f"Timer selesai: {end - self.start:.4f} detik")


# Menggunakan custom context manager
with TimerContext():
    # Simulasi operasi yang memakan waktu
    import time
    time.sleep(1)
    print("Operasi berjalan...")


# ===========================
# 9. EXCEPTION HANDLING
# ===========================
"""
Konsep: Menangani error yang mungkin terjadi saat program berjalan
tanpa membuat program crash. Prinsip: "Ask for forgiveness, not permission".
"""

print("\n=== 9. EXCEPTION HANDLING ===")


def bagi_angka(a, b):
    """Fungsi pembagian dengan error handling"""
    try:
        hasil = a / b
        return hasil
    except ZeroDivisionError:
        print("Error: Tidak bisa membagi dengan nol!")
        return None
    except TypeError:
        print("Error: Tipe data tidak valid untuk pembagian!")
        return None
    except Exception as e:
        print(f"Error tidak terduga: {e}")
        return None
    else:
        print("Pembagian berhasil dilakukan")
    finally:
        print("Blok finally selalu dijalankan")


# Test error handling
print("Test pembagian normal:")
hasil1 = bagi_angka(10, 2)
print(f"Hasil: {hasil1}\n")

print("Test pembagian dengan nol:")
hasil2 = bagi_angka(10, 0)
print(f"Hasil: {hasil2}\n")

print("Test pembagian dengan tipe data salah:")
hasil3 = bagi_angka(10, "dua")
print(f"Hasil: {hasil3}\n")


# ===========================
# 10. MODULES DAN PACKAGES
# ===========================
"""
Konsep: Modules adalah file Python yang berisi kode yang bisa digunakan ulang.
Packages adalah kumpulan modules dalam folder dengan file __init__.py
"""

print("\n=== 10. MODULES DAN PACKAGES ===")

# Import built-in modules
import math
import random
from datetime import datetime, timedelta

print("Menggunakan built-in modules:")
print(f"Pi: {math.pi}")
print(f"Akar kuadrat 16: {math.sqrt(16)}")
print(f"Angka random 1-10: {random.randint(1, 10)}")
print(f"Waktu sekarang: {datetime.now()}")
print(f"Besok: {datetime.now() + timedelta(days=1)}")

# Cara import yang berbeda
import random as rnd  # Alias
from math import pi, sqrt  # Import fungsi spesifik

print(f"\nMenggunakan alias dan import spesifik:")
print(f"Random dengan alias: {rnd.choice(['a', 'b', 'c'])}")
print(f"Pi langsung: {pi}")
print(f"Sqrt langsung: {sqrt(25)}")


# ===========================
# 11. PEP 8 (STYLE GUIDE)
# ===========================
"""
Konsep: PEP 8 adalah panduan style untuk menulis kode Python yang konsisten
dan mudah dibaca. "Code is read more often than it is written."
"""

print("\n=== 11. PEP 8 STYLE GUIDE ===")

# Contoh penamaan yang baik (snake_case)
nama_lengkap = "Indra Pratama"  # Good
jumlah_mahasiswa = 100  # Good

# Contoh penamaan yang buruk
# namaLengkap = "Indra"  # Bad (camelCase)
# JumlahMahasiswa = 100  # Bad (PascalCase)

# Konstanta menggunakan UPPER_CASE
MAX_STUDENTS = 50
PI_VALUE = 3.14159

print("PEP 8 Guidelines:")
print("- Variabel: snake_case")
print("- Konstanta: UPPER_CASE") 
print("- Class: PascalCase")
print("- Function: snake_case")
print("- Indentasi: 4 spasi")
print("- Panjang baris maksimal: 79 karakter")
print("- 2 baris kosong sebelum class/function definition")


# ===========================
# 12. LEGB RULE (SCOPE)
# ===========================
"""
Konsep: LEGB adalah urutan Python mencari variabel:
L - Local (dalam fungsi)
E - Enclosing (dalam fungsi yang membungkus)
G - Global (level module)
B - Built-in (built-in namespace)
"""

print("\n=== 12. LEGB RULE (SCOPE) ===")

# Global scope
x = "global x"


def outer_function():
    # Enclosing scope
    x = "enclosing x"
    
    def inner_function():
        # Local scope
        x = "local x"
        print(f"Dalam inner_function: {x}")
    
    def inner_function2():
        # Menggunakan enclosing scope
        print(f"Dalam inner_function2: {x}")
    
    print(f"Dalam outer_function: {x}")
    inner_function()
    inner_function2()


print(f"Global scope: {x}")
outer_function()

# Built-in scope (contoh: len, print, max adalah built-in)
print(f"Built-in function len: {len([1, 2, 3])}")


# ===========================
# KESIMPULAN
# ===========================

print("\n" + "="*50)
print("KESIMPULAN KONSEP PYTHON")
print("="*50)

konsep_penting = [
    "1. Dynamic Typing - Fleksibilitas tipe data",
    "2. Indentation - Struktur kode dengan spasi",
    "3. OOP - Pemrograman berbasis objek",
    "4. Duck Typing - Yang penting method-nya ada",
    "5. List Comprehension - Cara singkat buat list",
    "6. Generators - Hemat memori dengan lazy evaluation",
    "7. Decorators - Modifikasi fungsi tanpa ubah kode",
    "8. Context Managers - Kelola resource dengan aman",
    "9. Exception Handling - Tangani error dengan elegan",
    "10. Modules/Packages - Organisasi kode yang baik",
    "11. PEP 8 - Style guide untuk kode yang konsisten",
    "12. LEGB Rule - Cara Python mencari variabel"
]

for konsep in konsep_penting:
    print(konsep)

print("\nTips untuk pemula:")
print("- Mulai dengan konsep dasar (1-3)")
print("- Praktik langsung dengan contoh kode")
print("- Pahami error handling untuk debugging")
print("- Ikuti PEP 8 untuk kode yang rapi")
print("- Gunakan list comprehension untuk kode yang efisien")

print("\nSelamat belajar konsep Python! 🐍")