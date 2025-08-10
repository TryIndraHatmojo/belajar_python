nama = "Beau"

print(isinstance(nama, str))
print(isinstance(3, int))
print(isinstance(float(2), float), float(2))

# Tipe data dasar di Python

# 1. int (bilangan bulat)
angka = 10  # Contoh bilangan bulat

# 2. float (bilangan desimal)
desimal = 3.14  # Contoh bilangan desimal

# 3. str (string, teks)
teks = "Halo Dunia"  # Contoh teks

# 4. bool (boolean, True/False)
benar = True  # Nilai benar
salah = False  # Nilai salah

# 5. list (daftar, bisa berisi banyak nilai)
daftar = [1, 2, 3, "empat"]  # Daftar dengan berbagai tipe data

# 6. tuple (mirip list, tapi tidak bisa diubah)
tupel = (1, 2, 3)  # Tuple

# 7. dict (kamus, pasangan key-value)
kamus = {"nama": "Andi", "umur": 20}  # Kamus dengan key dan value

# 8. set (himpunan, elemen unik)
himpunan = {1, 2, 3, 3}  # Himpunan, nilai yang sama hanya muncul sekali

# Mengecek tipe data
print(type(angka))      # <class 'int'>
print(type(desimal))    # <class 'float'>
print(type(teks))       # <class 'str'>
print(type(benar))      # <class 'bool'>
print(type(daftar))     # <class 'list'>
print(type(tupel))      # <class 'tuple'>
print(type(kamus))      # <class 'dict'>
print(type(himpunan))   # <class 'set'>
