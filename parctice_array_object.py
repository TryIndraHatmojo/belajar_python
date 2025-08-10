list_angka = [1, 2, 3, 4, 5]
list_huruf = ['a', 'b', 'c', 'd', 'e']

print("huruf terakhir:", list_huruf[-1])
print("slice list angka:", list_angka[1:4])  # Mengambil elemen dari index 1 sampai 3
print("jumlah elemen:", len(list_angka))  # Menghitung jumlah elemen

hobi = ["membaca", "menulis", "bermain"]
hobi.remove("menulis")  # Menghapus hobi "menulis"
print(f"Hobi saya adalah {hobi[0]}, {hobi[1]}, dan {not hobi[2] if "" else hobi[2]}.")
hobi.insert(2, "berkebun")  # Menambahkan hobi baru
print("Hobi saya sekarang:", hobi)
hobi.extend(["bermain musik", "berolahraga"])  # Menambahkan beberapa hobi sekaligus
print("Hobi saya setelah diperbarui:", hobi)


list1 = [1, 2, 3]
list2 = [4, 5, 6]
list3 = [4, 2, 6]
list4 = list1 + list2 + list3  # Menggabungkan dua list
print("List setelah digabung:", list4)
print("duplikasi elemen:", list(set(list4)))  # Menghapus duplikasi dengan set
