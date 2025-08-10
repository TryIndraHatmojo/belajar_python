# DAFTAR BUILT-IN FUNCTION PYTHON
# Penjelasan dan contoh dalam bahasa Indonesia
# Sumber: https://docs.python.org/3/library/functions.html

"""
Berikut adalah built-in function yang paling sering digunakan di Python:
"""

# abs(x): Mengembalikan nilai absolut dari x
print(abs(-10))  # 10

# all(iterable): True jika semua elemen iterable bernilai True
print(all([True, True, 1]))  # True

# any(iterable): True jika ada minimal satu elemen iterable bernilai True
print(any([False, 0, "Halo"]))  # True

# ascii(object): Mengembalikan representasi string ASCII dari object
print(ascii("Halo dunia ☺"))  # 'Halo dunia \u263a'

# bin(x): Mengubah integer ke string biner
print(bin(10))  # '0b1010'

# bool(x): Mengubah nilai ke tipe boolean
print(bool(0))  # False

# bytearray([source[, encoding[, errors]]]): Membuat array byte
ba = bytearray("abc", "utf-8")
print(ba)  # bytearray(b'abc')

# bytes([source[, encoding[, errors]]]): Membuat objek bytes
b = bytes("abc", "utf-8")
print(b)  # b'abc'

# callable(object): True jika object bisa dipanggil (fungsi, class, dll)
def f(): pass
print(callable(f))  # True

# chr(i): Mengubah integer ke karakter Unicode
print(chr(65))  # 'A'

# classmethod(function): Membuat method class
# (Biasanya digunakan dalam class, contoh di bawah)

class Contoh:
    @classmethod
    def halo(cls):
        print("Halo dari classmethod!")
Contoh.halo()

# compile(source, filename, mode): Compile kode Python ke objek code
# (Jarang digunakan pemula)

# complex([real[, imag]]): Membuat bilangan kompleks
z = complex(2, 3)
print(z)  # (2+3j)

# delattr(object, name): Menghapus atribut dari object
class Orang:
    nama = "Andi"
delattr(Orang, "nama")
# print(Orang.nama)  # Akan error karena sudah dihapus

# dict([mapping]): Membuat dictionary baru
d = dict(a=1, b=2)
print(d)

# dir([object]): Menampilkan daftar atribut dan method dari object
print(dir(d))

# divmod(a, b): Mengembalikan tuple (hasil bagi, sisa bagi)
print(divmod(10, 3))  # (3, 1)

# enumerate(iterable, start=0): Mengembalikan tuple (index, value)
for i, v in enumerate(["a", "b", "c"]):
    print(i, v)

# eval(expression): Mengeksekusi string sebagai kode Python
print(eval("2 + 3"))  # 5

# exec(object): Mengeksekusi kode Python dari string/object
exec("x = 5\nprint(x)")

# filter(function, iterable): Memfilter iterable dengan fungsi
genap = list(filter(lambda x: x % 2 == 0, range(10)))
print(genap)

# float([x]): Mengubah ke float
print(float("3.14"))

# format(value, format_spec): Format string
print(format(1000, ","))  # '1,000'

# frozenset([iterable]): Membuat set yang tidak bisa diubah
fs = frozenset([1, 2, 3])
print(fs)

# getattr(object, name[, default]): Mengambil atribut dari object
class Hewan:
    suara = "meow"
print(getattr(Hewan, "suara"))

# globals(): Mengembalikan dictionary global namespace
print(globals().keys())

# hasattr(object, name): Mengecek apakah object punya atribut tertentu
print(hasattr(Hewan, "suara"))  # True

# hash(object): Mengembalikan nilai hash dari object
print(hash("abc"))

# help([object]): Menampilkan dokumentasi bantuan
# help(print)  # Akan menampilkan dokumentasi print

# hex(x): Mengubah integer ke string heksadesimal
print(hex(255))  # '0xff'

# id(object): Mengembalikan alamat memori object
x = 10
print(id(x))

# input([prompt]): Menerima input dari user
# nama = input("Masukkan nama: ")

# int([x]): Mengubah ke integer
print(int("123"))

# isinstance(object, classinfo): Mengecek tipe object
print(isinstance(10, int))  # True

# issubclass(class, classinfo): Mengecek apakah class turunan dari class lain
class A: pass
class B(A): pass
print(issubclass(B, A))  # True

# iter(object): Mengembalikan iterator dari object
it = iter([1, 2, 3])
print(next(it))

# len(s): Panjang dari object (string, list, dll)
print(len([1, 2, 3]))

# list([iterable]): Membuat list baru
print(list("abc"))

# locals(): Mengembalikan dictionary local namespace
def f():
    x = 1
    print(locals())
f()

# map(function, iterable): Menerapkan fungsi ke setiap elemen iterable
kuadrat = list(map(lambda x: x**2, range(5)))
print(kuadrat)

# max(iterable): Nilai maksimum
print(max([1, 5, 3]))

# memoryview(obj): Membuat memoryview dari bytes
mv = memoryview(b"abc")
print(mv[0])

# min(iterable): Nilai minimum
print(min([1, 5, 3]))

# next(iterator): Mengambil elemen berikutnya dari iterator
it = iter([10, 20, 30])
print(next(it))

# object(): Membuat object baru
obj = object()
print(type(obj))

# oct(x): Mengubah integer ke string oktal
print(oct(8))  # '0o10'

# open(file, mode): Membuka file
# with open("test.txt", "w") as f:
#     f.write("Halo")

# ord(c): Mengubah karakter ke integer Unicode
print(ord("A"))  # 65

# pow(x, y[, z]): Pangkat (x**y) atau modulo
print(pow(2, 3))  # 8

# print(*objects): Menampilkan output ke layar
print("Halo Python!")

# property(fget, fset, fdel, doc): Membuat property dalam class
class Siswa:
    def __init__(self, nama):
        self._nama = nama
    @property
    def nama(self):
        return self._nama
s = Siswa("Andi")
print(s.nama)

# range(stop) / range(start, stop, step): Membuat urutan angka
for i in range(3):
    print(i)

# repr(object): Representasi string dari object
print(repr([1, 2, 3]))

# reversed(seq): Membalik urutan
print(list(reversed([1, 2, 3])))

# round(number[, ndigits]): Membulatkan angka
print(round(3.14159, 2))  # 3.14

# set([iterable]): Membuat set baru
print(set([1, 2, 2, 3]))

# setattr(object, name, value): Mengatur atribut object
setattr(s, "kelas", "X")
print(s.kelas)

# slice(start, stop, step): Membuat objek slice
sl = slice(1, 5, 2)
print([0, 1, 2, 3, 4, 5][sl])

# sorted(iterable): Mengurutkan iterable
print(sorted([3, 1, 2]))

# staticmethod(function): Membuat static method dalam class
class Demo:
    @staticmethod
    def sapa():
        print("Halo dari staticmethod!")
Demo.sapa()

# str(object): Mengubah ke string
print(str(123))

# sum(iterable): Menjumlahkan semua elemen
print(sum([1, 2, 3]))

# super(): Mengakses parent class
class Induk:
    def halo(self):
        print("Halo dari Induk")
class Anak(Induk):
    def halo(self):
        super().halo()
        print("Halo dari Anak")
anak = Anak()
anak.halo()

# tuple([iterable]): Membuat tuple baru
print(tuple([1, 2, 3]))

# type(object): Mengembalikan tipe object
print(type("abc"))

# vars([object]): Mengembalikan __dict__ dari object
print(vars(s))

# zip(*iterables): Menggabungkan beberapa iterable
print(list(zip([1, 2, 3], ["a", "b", "c"])))

# __import__(name): Import module secara dinamis
math_mod = __import__("math")
print(math_mod.sqrt(16))

# Semua built-in function di atas bisa dipelajari lebih lanjut di dokumentasi resmi Python.
