"""
Konsep Truthy dan Falsy di Python
---------------------------------
Dalam Python, setiap nilai bisa dianggap sebagai True (truthy) atau False (falsy)
saat digunakan dalam konteks logika (if, while, dll).

Nilai yang dianggap Falsy (akan diperlakukan sebagai False):
- None
- False
- 0 (semua tipe angka: 0, 0.0, 0j)
- "" (string kosong)
- [] (list kosong)
- {} (dict kosong)
- set() (set kosong)
- tuple kosong: ()

Selain itu, semua nilai lain dianggap Truthy (akan diperlakukan sebagai True).
"""

# Contoh penggunaan truthy dan falsy
data_list = []
if data_list:
    print("List tidak kosong (truthy)")
else:
    print("List kosong (falsy)")

angka = 0
if angka:
    print("Angka bukan nol (truthy)")
else:
    print("Angka adalah nol (falsy)")

teks = "Halo"
if teks:
    print("String tidak kosong (truthy)")
else:
    print("String kosong (falsy)")

# Bisa juga digunakan langsung di kondisi
if not isinstance(1, str):
    print("1 bukan string")

