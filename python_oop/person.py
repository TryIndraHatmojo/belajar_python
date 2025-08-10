# Contoh Class OOP: Person
# File ini berisi class Person dengan atribut, method, dan constructor

class Person:
    """Class untuk merepresentasikan seseorang"""
    def __init__(self, nama, umur, pekerjaan):
        self.nama = nama
        self.umur = umur
        self.pekerjaan = pekerjaan
        self.hobi = []

    def sapa(self):
        print(f"Halo, nama saya {self.nama}, umur {self.umur} tahun, bekerja sebagai {self.pekerjaan}.")

    def tambah_hobi(self, hobi_baru):
        self.hobi.append(hobi_baru)
        print(f"Hobi {hobi_baru} ditambahkan untuk {self.nama}.")

    def daftar_hobi(self):
        if self.hobi:
            print(f"Hobi {self.nama}: {', '.join(self.hobi)}")
        else:
            print(f"{self.nama} belum punya hobi.")

    def ulang_tahun(self):
        self.umur += 1
        print(f"Selamat ulang tahun, {self.nama}! Umur sekarang: {self.umur}")

    def info(self):
        return f"{self.nama} ({self.umur} tahun) - {self.pekerjaan}"
