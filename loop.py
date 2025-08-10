# CONTOH-CONTOH LOOP DI PYTHON
# Panduan lengkap berbagai jenis loop dan penggunaannya

"""
Python memiliki 2 jenis loop utama:
1. for loop - untuk iterasi yang sudah diketahui jumlahnya
2. while loop - untuk iterasi berdasarkan kondisi

Juga akan mencakup: break, continue, else clause, dan nested loop
"""

# ===========================
# 1. FOR LOOP DASAR
# ===========================
print("=== 1. FOR LOOP DASAR ===")

# Loop dengan range
print("Loop dengan range(5):")
for i in range(5):
    print(f"Angka: {i}")

print("\nLoop dengan range(2, 8):")
for i in range(2, 8):
    print(f"Angka: {i}")

print("\nLoop dengan range(0, 10, 2) - step 2:")
for i in range(0, 10, 2):
    print(f"Angka genap: {i}")

print("\nLoop mundur dengan range(10, 0, -1):")
for i in range(10, 0, -1):
    print(f"Countdown: {i}")
print("Start!")


# ===========================
# 2. FOR LOOP DENGAN LIST/STRING
# ===========================
print("\n=== 2. FOR LOOP DENGAN LIST/STRING ===")

# Loop dengan list
buah = ["apel", "jeruk", "pisang", "mangga"]
print("Loop dengan list buah:")
for item in buah:
    print(f"Buah: {item}")

# Loop dengan string
kata = "Python"
print("\nLoop dengan string:")
for huruf in kata:
    print(f"Huruf: {huruf}")

# Loop dengan tuple
koordinat = (10, 20, 30)
print("\nLoop dengan tuple:")
for nilai in koordinat:
    print(f"Koordinat: {nilai}")

# Loop dengan set
angka_unik = {1, 3, 5, 7, 9}
print("\nLoop dengan set:")
for angka in angka_unik:
    print(f"Angka unik: {angka}")


# ===========================
# 3. ENUMERATE - LOOP DENGAN INDEX
# ===========================
print("\n=== 3. ENUMERATE - LOOP DENGAN INDEX ===")

makanan = ["nasi", "ayam", "sayur", "buah"]

print("Dengan enumerate (index mulai 0):")
for index, item in enumerate(makanan):
    print(f"{index}. {item}")

print("\nDengan enumerate (index mulai 1):")
for index, item in enumerate(makanan, start=1):
    print(f"Menu {index}: {item}")

# Contoh praktis: mencari posisi elemen
cari_item = "sayur"
for index, item in enumerate(makanan):
    if item == cari_item:
        print(f"'{cari_item}' ditemukan di posisi index {index}")
        break


# ===========================
# 4. ZIP - LOOP MULTIPLE LISTS
# ===========================
print("\n=== 4. ZIP - LOOP MULTIPLE LISTS ===")

nama = ["Andi", "Budi", "Cici", "Dedi"]
umur = [25, 30, 22, 28]
kota = ["Jakarta", "Bandung", "Surabaya", "Yogyakarta"]

print("Loop dengan zip:")
for n, u, k in zip(nama, umur, kota):
    print(f"{n} ({u} tahun) tinggal di {k}")

# Zip dengan list berbeda panjang
list1 = [1, 2, 3, 4, 5]
list2 = ['a', 'b', 'c']
print("\nZip dengan list berbeda panjang:")
for angka, huruf in zip(list1, list2):
    print(f"{angka} -> {huruf}")


# ===========================
# 5. DICTIONARY LOOP
# ===========================
print("\n=== 5. DICTIONARY LOOP ===")

siswa = {
    "nama": "Andi",
    "umur": 20,
    "jurusan": "Informatika",
    "nilai": 85
}

print("Loop keys saja:")
for key in siswa:
    print(f"Key: {key}")

print("\nLoop keys dan values:")
for key, value in siswa.items():
    print(f"{key}: {value}")

print("\nLoop values saja:")
for value in siswa.values():
    print(f"Value: {value}")

# Dictionary berisi list
mahasiswa = {
    "Andi": [85, 90, 78],
    "Budi": [92, 88, 95],
    "Cici": [78, 85, 82]
}

print("\nLoop dictionary dengan list values:")
for nama, nilai_list in mahasiswa.items():
    rata_rata = sum(nilai_list) / len(nilai_list)
    print(f"{nama}: nilai = {nilai_list}, rata-rata = {rata_rata:.1f}")


# ===========================
# 6. WHILE LOOP
# ===========================
print("\n=== 6. WHILE LOOP ===")

# While loop sederhana
print("While loop sederhana:")
counter = 0
while counter < 5:
    print(f"Counter: {counter}")
    counter += 1

# While loop dengan input user (simulasi)
print("\nContoh while loop dengan validasi:")
attempts = 0
max_attempts = 3
password_benar = "123456"

while attempts < max_attempts:
    # Simulasi input password
    password_input = "wrong" if attempts < 2 else "123456"
    print(f"Attempt {attempts + 1}: Testing password '{password_input}'")
    
    if password_input == password_benar:
        print("Password benar! Login berhasil.")
        break
    else:
        attempts += 1
        print(f"Password salah. Sisa percobaan: {max_attempts - attempts}")

if attempts == max_attempts:
    print("Terlalu banyak percobaan gagal. Akun diblokir.")

# While loop untuk menghitung faktorial
print("\nMenghitung faktorial dengan while loop:")
n = 5
faktorial = 1
temp = n

while temp > 0:
    faktorial *= temp
    temp -= 1

print(f"Faktorial {n} = {faktorial}")


# ===========================
# 7. BREAK DAN CONTINUE
# ===========================
print("\n=== 7. BREAK DAN CONTINUE ===")

# Break - keluar dari loop
print("Contoh break - berhenti saat menemukan angka 7:")
for i in range(1, 11):
    if i == 7:
        print(f"Menemukan angka {i}, loop dihentikan!")
        break
    print(f"Angka: {i}")

# Continue - skip iterasi tertentu
print("\nContoh continue - skip angka genap:")
for i in range(1, 11):
    if i % 2 == 0:
        continue  # Skip angka genap
    print(f"Angka ganjil: {i}")

# Contoh praktis: mencari bilangan prima
print("\nMencari bilangan prima 2-20 dengan continue:")
for num in range(2, 21):
    is_prime = True
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            is_prime = False
            break
    
    if not is_prime:
        continue  # Skip jika bukan prima
    
    print(f"{num} adalah bilangan prima")


# ===========================
# 8. ELSE CLAUSE DALAM LOOP
# ===========================
print("\n=== 8. ELSE CLAUSE DALAM LOOP ===")

# For-else: else dijalankan jika loop selesai normal (tidak break)
print("For-else - mencari angka 15 dalam list:")
angka_list = [1, 5, 8, 12, 18, 25]

for angka in angka_list:
    print(f"Checking: {angka}")
    if angka == 15:
        print("Angka 15 ditemukan!")
        break
else:
    print("Angka 15 tidak ditemukan dalam list")

# While-else
print("\nWhile-else - countdown:")
countdown = 3
while countdown > 0:
    print(f"Countdown: {countdown}")
    countdown -= 1
else:
    print("Waktu habis! Loop selesai normal.")


# ===========================
# 9. NESTED LOOP (LOOP BERSARANG)
# ===========================
print("\n=== 9. NESTED LOOP ===")

# Nested loop sederhana
print("Tabel perkalian 3x3:")
for i in range(1, 4):
    for j in range(1, 4):
        hasil = i * j
        print(f"{i} x {j} = {hasil}", end="  ")
    print()  # New line setelah setiap baris

# Membuat pattern
print("\nPattern bintang:")
for i in range(1, 6):
    for j in range(i):
        print("*", end="")
    print()  # New line

# Matrix processing
print("\nProcessing matrix 2D:")
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

for i, row in enumerate(matrix):
    for j, value in enumerate(row):
        print(f"matrix[{i}][{j}] = {value}")


# ===========================
# 10. LIST COMPREHENSION (ALTERNATIF LOOP)
# ===========================
print("\n=== 10. LIST COMPREHENSION ===")

# Traditional loop vs list comprehension
print("Traditional loop vs List comprehension:")

# Dengan loop biasa
kuadrat_loop = []
for x in range(1, 6):
    kuadrat_loop.append(x**2)
print(f"Dengan loop: {kuadrat_loop}")

# Dengan list comprehension
kuadrat_comp = [x**2 for x in range(1, 6)]
print(f"Dengan comprehension: {kuadrat_comp}")

# List comprehension dengan kondisi
genap_kuadrat = [x**2 for x in range(1, 11) if x % 2 == 0]
print(f"Kuadrat angka genap: {genap_kuadrat}")

# Nested list comprehension
matrix_flatten = [item for row in matrix for item in row]
print(f"Matrix flatten: {matrix_flatten}")


# ===========================
# 11. CONTOH PRAKTIS LOOP
# ===========================
print("\n=== 11. CONTOH PRAKTIS ===")

# Contoh 1: Menghitung rata-rata nilai
nilai_siswa = [85, 92, 78, 88, 95, 82, 90]
total = 0
jumlah = 0

for nilai in nilai_siswa:
    total += nilai
    jumlah += 1

rata_rata = total / jumlah
print(f"Rata-rata nilai: {rata_rata:.2f}")

# Contoh 2: Mencari nilai tertinggi dan terendah
tertinggi = nilai_siswa[0]
terendah = nilai_siswa[0]

for nilai in nilai_siswa:
    if nilai > tertinggi:
        tertinggi = nilai
    if nilai < terendah:
        terendah = nilai

print(f"Nilai tertinggi: {tertinggi}")
print(f"Nilai terendah: {terendah}")

# Contoh 3: Menghitung frekuensi karakter
teks = "hello world"
frekuensi = {}

for char in teks:
    if char in frekuensi:
        frekuensi[char] += 1
    else:
        frekuensi[char] = 1

print(f"Frekuensi karakter dalam '{teks}':")
for char, count in frekuensi.items():
    print(f"'{char}': {count}")

# Contoh 4: FizzBuzz
print("\nFizzBuzz (1-20):")
for i in range(1, 21):
    if i % 15 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)

# Contoh 5: Membuat pyramid angka
print("\nPyramid angka:")
for i in range(1, 6):
    # Print spasi
    for j in range(5 - i):
        print(" ", end="")
    
    # Print angka naik
    for j in range(1, i + 1):
        print(j, end="")
    
    # Print angka turun
    for j in range(i - 1, 0, -1):
        print(j, end="")
    
    print()  # New line


# ===========================
# 12. LOOP PERFORMANCE TIPS
# ===========================
print("\n=== 12. PERFORMANCE TIPS ===")

import time

# Tip 1: List comprehension lebih cepat dari loop biasa
print("Perbandingan performa:")

# Dengan loop biasa
start = time.time()
result_loop = []
for i in range(10000):
    if i % 2 == 0:
        result_loop.append(i**2)
end = time.time()
print(f"Loop biasa: {end - start:.4f} detik")

# Dengan list comprehension
start = time.time()
result_comp = [i**2 for i in range(10000) if i % 2 == 0]
end = time.time()
print(f"List comprehension: {end - start:.4f} detik")

# Tip 2: Enumerate lebih baik dari range(len())
data = ['a', 'b', 'c', 'd', 'e'] * 1000

# Cara yang kurang efisien
start = time.time()
for i in range(len(data)):
    item = data[i]
end = time.time()
print(f"range(len()): {end - start:.4f} detik")

# Cara yang lebih efisien
start = time.time()
for i, item in enumerate(data):
    pass
end = time.time()
print(f"enumerate(): {end - start:.4f} detik")


# ===========================
# KESIMPULAN
# ===========================
print("\n" + "="*60)
print("RINGKASAN JENIS-JENIS LOOP DI PYTHON:")
print("="*60)

loop_types = {
    "For Loop": [
        "for i in range(n)",
        "for item in list",
        "for i, item in enumerate(list)",
        "for key, value in dict.items()"
    ],
    "While Loop": [
        "while condition:",
        "while True: (dengan break)",
        "while counter < max:"
    ],
    "Loop Control": [
        "break - keluar dari loop",
        "continue - skip iterasi",
        "else - dijalankan jika loop selesai normal"
    ],
    "Advanced": [
        "Nested loop",
        "List comprehension",
        "Generator expression"
    ]
}

for kategori, items in loop_types.items():
    print(f"\n{kategori}:")
    for item in items:
        print(f"  • {item}")

print("\nTIPS PENTING:")
print("• Gunakan for loop untuk iterasi yang sudah diketahui")
print("• Gunakan while loop untuk iterasi berdasarkan kondisi")
print("• List comprehension lebih cepat untuk operasi sederhana")
print("• enumerate() lebih baik dari range(len())")
print("• Hati-hati dengan infinite loop di while")
print("• Gunakan break dan continue untuk kontrol flow")

print("\nSelamat berlatih loop di Python! 🐍")