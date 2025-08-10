# STRING MANIPULATION DI PYTHON
# Kumpulan lengkap method dan fungsi untuk manipulasi string

"""
String di Python adalah immutable (tidak bisa diubah).
Setiap operasi string menghasilkan string baru, bukan mengubah yang asli.
Berikut adalah method dan fungsi yang paling berguna untuk manipulasi string.
"""

# ===========================
# 1. CASE MANIPULATION (Mengubah Huruf Besar/Kecil)
# ===========================
print("=== 1. CASE MANIPULATION ===")

teks = "Belajar Python Programming"
print(f"Teks asli: '{teks}'")

# Method case manipulation
print(f"lower(): '{teks.lower()}'")           # huruf kecil semua
print(f"upper(): '{teks.upper()}'")           # huruf besar semua
print(f"title(): '{teks.title()}'")           # huruf kapital di awal kata
print(f"capitalize(): '{teks.capitalize()}'") # huruf kapital di awal kalimat
print(f"swapcase(): '{teks.swapcase()}'")     # tukar besar-kecil

# Contoh praktis: normalisasi input
nama_input = "  ANDI PRATAMA  "
nama_bersih = nama_input.strip().title()
print(f"Input: '{nama_input}' -> Hasil: '{nama_bersih}'")


# ===========================
# 2. WHITESPACE MANIPULATION (Spasi dan Tab)
# ===========================
print("\n=== 2. WHITESPACE MANIPULATION ===")

teks_kotor = "  \t  Halo Dunia  \n  "
print(f"Teks kotor: '{teks_kotor}'")

# Menghapus whitespace
print(f"strip(): '{teks_kotor.strip()}'")         # hapus di awal dan akhir
print(f"lstrip(): '{teks_kotor.lstrip()}'")       # hapus di awal saja
print(f"rstrip(): '{teks_kotor.rstrip()}'")       # hapus di akhir saja

# Menghapus karakter tertentu
teks_char = "...Hello World!!!"
print(f"strip('.'): '{teks_char.strip('.')}'")     # hapus titik
print(f"strip('.!'): '{teks_char.strip('.!')}'")   # hapus titik dan seru

# Padding (menambah spasi/karakter)
kata = "Python"
print(f"center(20): '{kata.center(20)}'")          # rata tengah
print(f"ljust(15): '{kata.ljust(15)}'")            # rata kiri
print(f"rjust(15): '{kata.rjust(15)}'")            # rata kanan
print(f"zfill(10): '{kata.zfill(10)}'")            # padding dengan nol


# ===========================
# 3. SEARCHING AND CHECKING (Pencarian dan Pengecekan)
# ===========================
print("\n=== 3. SEARCHING AND CHECKING ===")

kalimat = "Python adalah bahasa pemrograman yang powerful"
print(f"Kalimat: '{kalimat}'")

# Pencarian
print(f"find('bahasa'): {kalimat.find('bahasa')}")        # posisi (atau -1)
print(f"index('Python'): {kalimat.index('Python')}")      # posisi (atau error)
print(f"rfind('a'): {kalimat.rfind('a')}")                # cari dari kanan
print(f"count('a'): {kalimat.count('a')}")                # hitung kemunculan

# Pengecekan boolean
print(f"startswith('Python'): {kalimat.startswith('Python')}")
print(f"endswith('powerful'): {kalimat.endswith('powerful')}")
print(f"'bahasa' in kalimat: {'bahasa' in kalimat}")

# Pengecekan tipe karakter
teks_test = "Python123"
print(f"\nTeks test: '{teks_test}'")
print(f"isalpha(): {teks_test.isalpha()}")       # huruf semua
print(f"isdigit(): {teks_test.isdigit()}")       # angka semua
print(f"isalnum(): {teks_test.isalnum()}")       # huruf dan angka
print(f"islower(): {teks_test.islower()}")       # huruf kecil semua
print(f"isupper(): {teks_test.isupper()}")       # huruf besar semua


# ===========================
# 4. SPLITTING AND JOINING (Memisah dan Menggabung)
# ===========================
print("\n=== 4. SPLITTING AND JOINING ===")

# Split (memisah string)
kalimat_split = "apel,jeruk,pisang,anggur"
buah_list = kalimat_split.split(",")
print(f"split(','): {buah_list}")

# Split dengan parameter
teks_spasi = "satu dua tiga empat lima"
kata_list = teks_spasi.split()                    # split dengan spasi
print(f"split(): {kata_list}")

kata_terbatas = teks_spasi.split(" ", 2)          # split maksimal 2x
print(f"split(' ', 2): {kata_terbatas}")

# Splitlines (split per baris)
teks_baris = "Baris 1\nBaris 2\nBaris 3"
baris_list = teks_baris.splitlines()
print(f"splitlines(): {baris_list}")

# Join (menggabung list menjadi string)
kata_list = ["Python", "adalah", "bahasa", "pemrograman"]
kalimat_gabung = " ".join(kata_list)
print(f"join(): '{kalimat_gabung}'")

# Join dengan separator lain
nomor_list = ["081", "234", "567", "890"]
nomor_hp = "-".join(nomor_list)
print(f"join dengan '-': {nomor_hp}")


# ===========================
# 5. REPLACE AND TRANSLATE (Mengganti Karakter)
# ===========================
print("\n=== 5. REPLACE AND TRANSLATE ===")

teks_replace = "Saya suka makan nasi. Nasi sangat enak!"
print(f"Teks asli: '{teks_replace}'")

# Replace simple
teks_baru = teks_replace.replace("nasi", "roti")
print(f"replace('nasi', 'roti'): '{teks_baru}'")

# Replace dengan limit
teks_limit = teks_replace.replace("nasi", "roti", 1)  # ganti 1x saja
print(f"replace dengan limit 1: '{teks_limit}'")

# Translate (untuk multiple replacement)
translation_table = str.maketrans("aeiou", "12345")
teks_translate = "Hello World".translate(translation_table)
print(f"translate vokal ke angka: '{teks_translate}'")

# Remove karakter dengan translate
hapus_vokal = str.maketrans("", "", "aeiouAEIOU")
teks_no_vokal = "Hello World".translate(hapus_vokal)
print(f"hapus vokal: '{teks_no_vokal}'")


# ===========================
# 6. FORMATTING (Format String)
# ===========================
print("\n=== 6. FORMATTING ===")

nama = "Andi"
umur = 25
nilai = 87.5

# Old style formatting (%)
format_lama = "Nama: %s, Umur: %d, Nilai: %.1f" % (nama, umur, nilai)
print(f"Format lama (%): {format_lama}")

# New style formatting (.format())
format_baru = "Nama: {}, Umur: {}, Nilai: {:.1f}".format(nama, umur, nilai)
print(f"Format baru: {format_baru}")

# Format dengan named parameters
format_named = "Nama: {n}, Umur: {u}, Nilai: {v:.1f}".format(
    n=nama, u=umur, v=nilai
)
print(f"Format named: {format_named}")

# f-string (Python 3.6+) - RECOMMENDED
format_fstring = f"Nama: {nama}, Umur: {umur}, Nilai: {nilai:.1f}"
print(f"f-string: {format_fstring}")

# Format angka
angka = 1234567.89
print(f"Format angka: {angka:,.2f}")              # dengan koma
print(f"Format persen: {0.125:.1%}")              # persen
print(f"Format padding: {42:05d}")                # padding zero
print(f"Format hex: {255:x}")                     # hexadecimal


# ===========================
# 7. ENCODING AND DECODING (Encoding/Decoding)
# ===========================
print("\n=== 7. ENCODING AND DECODING ===")

teks_unicode = "Halo 🐍 Python!"
print(f"Teks unicode: '{teks_unicode}'")

# Encode ke bytes
teks_bytes = teks_unicode.encode('utf-8')
print(f"encode('utf-8'): {teks_bytes}")

# Decode dari bytes
teks_decoded = teks_bytes.decode('utf-8')
print(f"decode('utf-8'): '{teks_decoded}'")

# Handling error encoding
teks_error = "Café"
try:
    teks_ascii = teks_error.encode('ascii')
except UnicodeEncodeError:
    print("Error encoding ke ASCII")
    teks_ascii = teks_error.encode('ascii', errors='ignore')
    print(f"Dengan ignore: {teks_ascii}")


# ===========================
# 8. ADVANCED STRING OPERATIONS
# ===========================
print("\n=== 8. ADVANCED STRING OPERATIONS ===")

# Partition (membagi string jadi 3 bagian)
email = "user@example.com"
sebelum, separator, sesudah = email.partition("@")
print(f"partition('@'): ('{sebelum}', '{separator}', '{sesudah}')")

# rpartition (partition dari kanan)
path = "/home/user/documents/file.txt"
folder, sep, filename = path.rpartition("/")
print(f"rpartition('/'): ('{folder}', '{sep}', '{filename}')")

# expandtabs (ganti tab dengan spasi)
teks_tab = "Nama:\tAndi\tUmur:\t25"
teks_expand = teks_tab.expandtabs(4)
print(f"expandtabs(4): '{teks_expand}'")

# casefold (lower yang lebih agresif untuk unicode)
teks_german = "ß"
print(f"lower(): '{teks_german.lower()}'")
print(f"casefold(): '{teks_german.casefold()}'")


# ===========================
# 9. PRACTICAL EXAMPLES (Contoh Praktis)
# ===========================
print("\n=== 9. CONTOH PRAKTIS ===")

# Validasi email sederhana
def validasi_email(email):
    email = email.strip().lower()
    if "@" in email and "." in email:
        local, domain = email.split("@", 1)
        if local and domain and "." in domain:
            return True
    return False

emails = ["user@example.com", "invalid-email", "test@domain.co.id"]
for email in emails:
    valid = validasi_email(email)
    print(f"Email '{email}': {'Valid' if valid else 'Invalid'}")

# Membersihkan dan format nama
def format_nama(nama_input):
    # Hapus spasi berlebih, jadikan title case
    nama_bersih = " ".join(nama_input.strip().split()).title()
    return nama_bersih

nama_kotor = "  andi   PRATAMA    susilo  "
nama_hasil = format_nama(nama_kotor)
print(f"Format nama: '{nama_kotor}' -> '{nama_hasil}'")

# Ekstrak nomor dari string
def ekstrak_nomor(teks):
    return ''.join(char for char in teks if char.isdigit())

teks_nomor = "Nomor HP: +62-812-3456-7890"
nomor_saja = ekstrak_nomor(teks_nomor)
print(f"Ekstrak nomor: '{teks_nomor}' -> '{nomor_saja}'")

# Membuat slug URL
def buat_slug(judul):
    # Lowercase, ganti spasi dengan dash, hapus karakter special
    slug = judul.lower().replace(" ", "-")
    slug = ''.join(char for char in slug if char.isalnum() or char == '-')
    return slug

judul_artikel = "Belajar Python: Tips & Tricks untuk Pemula!"
slug_url = buat_slug(judul_artikel)
print(f"Buat slug: '{judul_artikel}' -> '{slug_url}'")

# Password strength checker
def cek_password(password):
    kekuatan = []
    if len(password) >= 8:
        kekuatan.append("Panjang cukup")
    if any(c.islower() for c in password):
        kekuatan.append("Ada huruf kecil")
    if any(c.isupper() for c in password):
        kekuatan.append("Ada huruf besar")
    if any(c.isdigit() for c in password):
        kekuatan.append("Ada angka")
    if any(c in "!@#$%^&*" for c in password):
        kekuatan.append("Ada simbol")
    
    return kekuatan

password_test = "MyPass123!"
kekuatan_pass = cek_password(password_test)
print(f"Password '{password_test}': {', '.join(kekuatan_pass)}")


# ===========================
# 10. STRING TEMPLATES DAN TEMPLATING
# ===========================
print("\n=== 10. STRING TEMPLATES ===")

from string import Template

# Template sederhana
template = Template("Halo $nama, selamat datang di $aplikasi!")
pesan = template.substitute(nama="Andi", aplikasi="Python App")
print(f"Template: {pesan}")

# Safe substitute (tidak error jika variabel tidak ada)
template2 = Template("$produk seharga $harga")
pesan2 = template2.safe_substitute(produk="Laptop")
print(f"Safe substitute: {pesan2}")

# Multi-line template
template_email = Template("""
Kepada Yth. $nama,

Terima kasih telah bergabung dengan $perusahaan.
Akun Anda telah aktif dengan username: $username

Salam,
Tim $perusahaan
""")

email_content = template_email.substitute(
    nama="Budi Santoso",
    perusahaan="TechCorp",
    username="budi.santoso"
)
print("Template email:")
print(email_content)


# ===========================
# KESIMPULAN
# ===========================
print("\n" + "="*60)
print("RINGKASAN METHOD STRING YANG PALING BERGUNA:")
print("="*60)

method_penting = {
    "Case Manipulation": ["lower()", "upper()", "title()", "capitalize()"],
    "Whitespace": ["strip()", "lstrip()", "rstrip()", "center()"],
    "Searching": ["find()", "count()", "startswith()", "endswith()"],
    "Checking": ["isalpha()", "isdigit()", "isalnum()"],
    "Split/Join": ["split()", "join()", "splitlines()"],
    "Replace": ["replace()", "translate()"],
    "Formatting": ["format()", "f-string"],
    "Advanced": ["partition()", "expandtabs()"]
}

for kategori, methods in method_penting.items():
    print(f"\n{kategori}:")
    for method in methods:
        print(f"  • {method}")

print("\nTips Penting:")
print("• String di Python adalah immutable")
print("• Gunakan f-string untuk formatting modern")
print("• Method string tidak mengubah string asli")
print("• Kombinasikan method untuk hasil yang powerful")
print("• Selalu handle encoding/decoding dengan benar")

print("\nSelamat berlatih manipulasi string! 🐍")