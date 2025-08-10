# ARRAY (LIST) DAN OBJECT (DICTIONARY) MANIPULATION DI PYTHON
# Panduan lengkap untuk manipulasi data struktur yang paling sering digunakan

"""
Di Python:
- Array = List (mutable, ordered, allow duplicates)
- Object = Dictionary (mutable, unordered/ordered in Python 3.7+, key-value pairs)

File ini mencakup semua operasi penting untuk manipulasi list dan dictionary.
"""

# ===========================
# 1. LIST BASIC OPERATIONS
# ===========================
print("=== 1. LIST BASIC OPERATIONS ===")

# Membuat list
angka = [1, 2, 3, 4, 5]
buah = ["apel", "jeruk", "pisang"]
campuran = [1, "hello", 3.14, True, [1, 2]]

print(f"List angka: {angka}")
print(f"List buah: {buah}")
print(f"List campuran: {campuran}")

# Mengakses elemen
print(f"Elemen pertama: {buah[0]}")        # apel
print(f"Elemen terakhir: {buah[-1]}")      # pisang
print(f"Slice [1:3]: {angka[1:3]}")        # [2, 3]

# Mengubah elemen
buah[1] = "mangga"
print(f"Setelah diubah: {buah}")

# Panjang list
print(f"Panjang list angka: {len(angka)}")


# ===========================
# 2. LIST METHODS - MENAMBAH ELEMEN
# ===========================
print("\n=== 2. LIST METHODS - MENAMBAH ===")

hobi = ["membaca", "menulis"]
print(f"Hobi awal: {hobi}")

# append() - menambah 1 elemen di akhir
hobi.append("coding")
print(f"Setelah append: {hobi}")

# insert() - menambah di posisi tertentu
hobi.insert(1, "gaming")
print(f"Setelah insert: {hobi}")

# extend() - menambah beberapa elemen
hobi_baru = ["traveling", "photography"]
hobi.extend(hobi_baru)
print(f"Setelah extend: {hobi}")

# Operator + untuk menggabung (membuat list baru)
list1 = [1, 2, 3]
list2 = [4, 5, 6]
list_gabung = list1 + list2
print(f"Gabung dengan +: {list_gabung}")

# Operator * untuk duplikasi
list_duplikasi = [0] * 5
print(f"Duplikasi dengan *: {list_duplikasi}")


# ===========================
# 3. LIST METHODS - MENGHAPUS ELEMEN
# ===========================
print("\n=== 3. LIST METHODS - MENGHAPUS ===")

angka_hapus = [1, 2, 3, 4, 5, 3, 6]
print(f"List awal: {angka_hapus}")

# remove() - hapus elemen pertama yang ditemukan
angka_hapus.remove(3)  # hapus angka 3 yang pertama
print(f"Setelah remove(3): {angka_hapus}")

# pop() - hapus dan return elemen di index tertentu
elemen_pop = angka_hapus.pop()     # hapus elemen terakhir
print(f"Elemen yang di-pop: {elemen_pop}")
print(f"Setelah pop(): {angka_hapus}")

elemen_pop_index = angka_hapus.pop(1)  # hapus index 1
print(f"Pop index 1: {elemen_pop_index}")
print(f"Setelah pop(1): {angka_hapus}")

# del - hapus berdasarkan index atau slice
del angka_hapus[0]      # hapus index 0
print(f"Setelah del index 0: {angka_hapus}")

# clear() - hapus semua elemen
angka_copy = angka_hapus.copy()
angka_copy.clear()
print(f"Setelah clear(): {angka_copy}")


# ===========================
# 4. LIST METHODS - PENCARIAN DAN PENGURUTAN
# ===========================
print("\n=== 4. LIST METHODS - PENCARIAN DAN PENGURUTAN ===")

nilai = [85, 92, 78, 85, 90]
print(f"Nilai: {nilai}")

# count() - hitung kemunculan elemen
print(f"Jumlah nilai 85: {nilai.count(85)}")

# index() - cari posisi elemen pertama
print(f"Posisi nilai 92: {nilai.index(92)}")

# in operator - cek keberadaan elemen
print(f"Apakah 90 ada? {90 in nilai}")
print(f"Apakah 100 ada? {100 in nilai}")

# sort() - urutkan in-place (mengubah list asli)
nilai_copy = nilai.copy()
nilai_copy.sort()
print(f"Setelah sort(): {nilai_copy}")

nilai_copy.sort(reverse=True)
print(f"Sort descending: {nilai_copy}")

# sorted() - urutkan tanpa mengubah list asli
nilai_sorted = sorted(nilai)
print(f"Original: {nilai}")
print(f"Sorted baru: {nilai_sorted}")

# reverse() - balik urutan
nilai_reverse = nilai.copy()
nilai_reverse.reverse()
print(f"Setelah reverse(): {nilai_reverse}")


# ===========================
# 5. LIST COMPREHENSION DAN FILTERING
# ===========================
print("\n=== 5. LIST COMPREHENSION DAN FILTERING ===")

# List comprehension dasar
angka_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
kuadrat = [x**2 for x in angka_list]
print(f"Kuadrat: {kuadrat}")

# List comprehension dengan kondisi
genap = [x for x in angka_list if x % 2 == 0]
print(f"Angka genap: {genap}")

# List comprehension dengan if-else
label = ["genap" if x % 2 == 0 else "ganjil" for x in angka_list[:5]]
print(f"Label: {label}")

# Nested list comprehension
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flatten = [item for row in matrix for item in row]
print(f"Matrix flatten: {flatten}")

# Filter dengan function
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

angka_test = list(range(2, 20))
prima = [x for x in angka_test if is_prime(x)]
print(f"Bilangan prima: {prima}")


# ===========================
# 6. DICTIONARY BASIC OPERATIONS
# ===========================
print("\n=== 6. DICTIONARY BASIC OPERATIONS ===")

# Membuat dictionary
siswa = {
    "nama": "Andi",
    "umur": 20,
    "jurusan": "Informatika",
    "nilai": [85, 90, 78]
}

print(f"Dictionary siswa: {siswa}")

# Mengakses nilai
print(f"Nama: {siswa['nama']}")
print(f"Umur: {siswa.get('umur')}")           # lebih aman
print(f"IPK: {siswa.get('ipk', 'Tidak ada')}")  # dengan default

# Mengubah nilai
siswa["umur"] = 21
siswa["semester"] = 5
print(f"Setelah diubah: {siswa}")

# Menghapus key
del siswa["semester"]
# atau siswa.pop("semester")
print(f"Setelah hapus semester: {siswa}")


# ===========================
# 7. DICTIONARY METHODS
# ===========================
print("\n=== 7. DICTIONARY METHODS ===")

mahasiswa = {
    "andi": {"nilai": 85, "jurusan": "Informatika"},
    "budi": {"nilai": 90, "jurusan": "Sistem Informasi"},
    "cici": {"nilai": 78, "jurusan": "Informatika"}
}

# keys(), values(), items()
print(f"Keys: {list(mahasiswa.keys())}")
print(f"Values: {list(mahasiswa.values())}")
print(f"Items: {list(mahasiswa.items())}")

# Iterasi dictionary
print("\nIterasi dictionary:")
for nama in mahasiswa:  # iterasi keys
    print(f"{nama}: {mahasiswa[nama]}")

print("\nIterasi dengan items():")
for nama, data in mahasiswa.items():
    print(f"{nama} - Nilai: {data['nilai']}, Jurusan: {data['jurusan']}")

# update() - menggabung dictionary
data_baru = {
    "dedi": {"nilai": 88, "jurusan": "Teknik Elektro"},
    "evi": {"nilai": 92, "jurusan": "Informatika"}
}
mahasiswa.update(data_baru)
print(f"\nSetelah update: {list(mahasiswa.keys())}")

# setdefault() - set nilai jika key belum ada
mahasiswa.setdefault("fani", {"nilai": 80, "jurusan": "DKV"})
print(f"Setelah setdefault: {list(mahasiswa.keys())}")


# ===========================
# 8. DICTIONARY COMPREHENSION
# ===========================
print("\n=== 8. DICTIONARY COMPREHENSION ===")

# Dictionary comprehension dasar
angka_dict = {x: x**2 for x in range(1, 6)}
print(f"Kuadrat dict: {angka_dict}")

# Dengan kondisi
genap_dict = {x: x**2 for x in range(1, 11) if x % 2 == 0}
print(f"Kuadrat genap: {genap_dict}")

# Dari list ke dictionary
nama_list = ["andi", "budi", "cici"]
umur_list = [20, 21, 19]
nama_umur = {nama: umur for nama, umur in zip(nama_list, umur_list)}
print(f"Nama-umur dict: {nama_umur}")

# Transform dictionary
mahasiswa_transform = {
    nama: data["nilai"] for nama, data in mahasiswa.items()
    if data["jurusan"] == "Informatika"
}
print(f"Nilai mahasiswa Informatika: {mahasiswa_transform}")


# ===========================
# 9. ADVANCED LIST OPERATIONS
# ===========================
print("\n=== 9. ADVANCED LIST OPERATIONS ===")

# Enumerate - loop dengan index
buah_list = ["apel", "jeruk", "pisang", "mangga"]
print("Enumerate:")
for index, buah in enumerate(buah_list, 1):
    print(f"{index}. {buah}")

# Zip - gabung multiple lists
nama = ["Andi", "Budi", "Cici"]
nilai_math = [85, 90, 78]
nilai_science = [88, 85, 82]

print("\nZip multiple lists:")
for n, m, s in zip(nama, nilai_math, nilai_science):
    print(f"{n}: Math={m}, Science={s}")

# List slicing advanced
angka_slice = list(range(10))
print(f"Original: {angka_slice}")
print(f"Every 2nd: {angka_slice[::2]}")      # setiap 2 elemen
print(f"Reverse: {angka_slice[::-1]}")       # balik urutan
print(f"Middle: {angka_slice[2:8:2]}")       # middle dengan step

# Nested lists
matrix_2d = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(f"Matrix 2D: {matrix_2d}")
print(f"Element [1][2]: {matrix_2d[1][2]}")  # baris 1, kolom 2

# Transpose matrix
transpose = [[row[i] for row in matrix_2d] for i in range(len(matrix_2d[0]))]
print(f"Transpose: {transpose}")


# ===========================
# 10. PRACTICAL EXAMPLES
# ===========================
print("\n=== 10. CONTOH PRAKTIS ===")

# Contoh 1: Analisis data penjualan
penjualan = [
    {"produk": "Laptop", "harga": 15000000, "qty": 5},
    {"produk": "Mouse", "harga": 150000, "qty": 20},
    {"produk": "Keyboard", "harga": 300000, "qty": 15},
    {"produk": "Monitor", "harga": 2500000, "qty": 8}
]

# Total revenue per produk
print("Revenue per produk:")
for item in penjualan:
    revenue = item["harga"] * item["qty"]
    print(f"{item['produk']}: Rp {revenue:,}")

# Total revenue keseluruhan
total_revenue = sum(item["harga"] * item["qty"] for item in penjualan)
print(f"Total Revenue: Rp {total_revenue:,}")

# Produk dengan qty tertinggi
produk_terlaris = max(penjualan, key=lambda x: x["qty"])
print(f"Produk terlaris: {produk_terlaris['produk']} ({produk_terlaris['qty']} unit)")


# Contoh 2: Grouping data
mahasiswa_data = [
    {"nama": "Andi", "jurusan": "Informatika", "nilai": 85},
    {"nama": "Budi", "jurusan": "Informatika", "nilai": 90},
    {"nama": "Cici", "jurusan": "Sistem Informasi", "nilai": 78},
    {"nama": "Dedi", "jurusan": "Informatika", "nilai": 88},
    {"nama": "Evi", "jurusan": "Sistem Informasi", "nilai": 92}
]

# Group by jurusan
def group_by_jurusan(data):
    result = {}
    for mhs in data:
        jurusan = mhs["jurusan"]
        if jurusan not in result:
            result[jurusan] = []
        result[jurusan].append(mhs)
    return result

grouped = group_by_jurusan(mahasiswa_data)
print("\nGrouping by jurusan:")
for jurusan, mahasiswa_list in grouped.items():
    print(f"{jurusan}:")
    for mhs in mahasiswa_list:
        print(f"  - {mhs['nama']}: {mhs['nilai']}")


# Contoh 3: Data cleaning
data_kotor = [
    {"nama": "  Andi  ", "email": "ANDI@EMAIL.COM", "umur": "25"},
    {"nama": "Budi", "email": "budi@email.com", "umur": "invalid"},
    {"nama": "", "email": "cici@email.com", "umur": "22"},
]

def clean_data(data):
    cleaned = []
    for item in data:
        # Clean nama
        nama = item["nama"].strip()
        if not nama:  # skip jika nama kosong
            continue
            
        # Clean email
        email = item["email"].lower().strip()
        
        # Clean umur
        try:
            umur = int(item["umur"])
        except ValueError:
            umur = None
            
        cleaned.append({
            "nama": nama,
            "email": email,
            "umur": umur
        })
    
    return cleaned

data_bersih = clean_data(data_kotor)
print("\nData setelah cleaning:")
for item in data_bersih:
    print(item)


# Contoh 4: Search dan Filter
produk_catalog = [
    {"nama": "Laptop Gaming", "kategori": "Elektronik", "harga": 15000000},
    {"nama": "Mouse Gaming", "kategori": "Aksesoris", "harga": 500000},
    {"nama": "Keyboard Mechanical", "kategori": "Aksesoris", "harga": 1200000},
    {"nama": "Monitor 4K", "kategori": "Elektronik", "harga": 3500000},
    {"nama": "Smartphone", "kategori": "Elektronik", "harga": 8000000}
]

def search_produk(catalog, keyword=None, kategori=None, max_harga=None):
    result = catalog.copy()
    
    if keyword:
        result = [p for p in result if keyword.lower() in p["nama"].lower()]
    
    if kategori:
        result = [p for p in result if p["kategori"] == kategori]
    
    if max_harga:
        result = [p for p in result if p["harga"] <= max_harga]
    
    return result

# Test search
print("\nSearch 'Gaming' dengan budget max 1 juta:")
hasil_search = search_produk(produk_catalog, keyword="Gaming", max_harga=1000000)
for produk in hasil_search:
    print(f"- {produk['nama']}: Rp {produk['harga']:,}")


# ===========================
# 11. PERFORMANCE TIPS
# ===========================
print("\n=== 11. PERFORMANCE TIPS ===")

# List vs Set untuk membership testing
import time

big_list = list(range(10000))
big_set = set(big_list)

# Test dengan list (lambat)
start = time.time()
result_list = 9999 in big_list
end = time.time()
print(f"Search in list: {end - start:.6f} seconds")

# Test dengan set (cepat)
start = time.time()
result_set = 9999 in big_set
end = time.time()
print(f"Search in set: {end - start:.6f} seconds")

# Dictionary untuk lookup (cepat)
mahasiswa_dict = {mhs["nama"]: mhs for mhs in mahasiswa_data}
print(f"Lookup Andi: {mahasiswa_dict.get('Andi')}")

# List comprehension vs loop biasa
print("\nList comprehension vs loop:")

# Dengan loop biasa
start = time.time()
result_loop = []
for i in range(1000):
    if i % 2 == 0:
        result_loop.append(i**2)
end = time.time()
print(f"Loop biasa: {end - start:.6f} seconds")

# Dengan list comprehension
start = time.time()
result_comp = [i**2 for i in range(1000) if i % 2 == 0]
end = time.time()
print(f"List comprehension: {end - start:.6f} seconds")


# ===========================
# KESIMPULAN
# ===========================
print("\n" + "="*60)
print("RINGKASAN METHOD ARRAY/LIST DAN OBJECT/DICTIONARY:")
print("="*60)

list_methods = {
    "Menambah": ["append()", "insert()", "extend()"],
    "Menghapus": ["remove()", "pop()", "clear()", "del"],
    "Pencarian": ["index()", "count()", "in operator"],
    "Sorting": ["sort()", "sorted()", "reverse()"],
    "Akses": ["[index]", "[start:end:step]"],
    "Lainnya": ["copy()", "len()"]
}

dict_methods = {
    "Akses": ["dict[key]", "get()", "setdefault()"],
    "Iterasi": ["keys()", "values()", "items()"],
    "Modifikasi": ["update()", "pop()", "clear()"],
    "Comprehension": ["{k:v for k,v in items}"]
}

print("\nLIST METHODS:")
for kategori, methods in list_methods.items():
    print(f"{kategori}: {', '.join(methods)}")

print("\nDICTIONARY METHODS:")
for kategori, methods in dict_methods.items():
    print(f"{kategori}: {', '.join(methods)}")

print("\nTIPS PENTING:")
print("• List untuk data berurutan, Dict untuk data key-value")
print("• Gunakan list comprehension untuk performa lebih baik")
print("• Set untuk membership testing yang cepat")
print("• Dictionary untuk lookup data yang efisien")
print("• Hati-hati dengan mutable objects dalam nested structure")

print("\nSelamat berlatih manipulasi data! 🐍")