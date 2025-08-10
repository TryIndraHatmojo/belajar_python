# Demo OOP: Import dan Penerapan Class dari File Lain
# File ini mengimpor class Person dari python_oop/person.py dan menerapkan OOP

from python_oop.person import Person

# Membuat objek dari class Person
data_person = Person("Andi", 25, "Programmer")
data_person.sapa()
data_person.tambah_hobi("membaca")
data_person.tambah_hobi("bersepeda")
data_person.daftar_hobi()
data_person.ulang_tahun()
print(data_person.info())

# Membuat beberapa objek
person2 = Person("Budi", 30, "Designer")
person2.sapa()
person2.tambah_hobi("melukis")
person2.daftar_hobi()

# List of objects
orang_list = [data_person, person2]
print("\nDaftar semua orang:")
for orang in orang_list:
    print(orang.info())
