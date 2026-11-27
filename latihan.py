# A. Membuat list nama penumpang
penumpang = ["William", "Kate", "Anderson", "Jame", "Mady"]

print("A. Daftar penumpang awal:")
print(penumpang)


# B. Menambahkan Jones pada posisi terakhir (nomor 6)
penumpang.append("Jones")

print("\nB. Setelah Jones ditambahkan:")
print(penumpang)


# C. Mengubah Anderson menjadi Grace
penumpang[2] = "Grace"

print("\nC. Setelah Anderson diganti Grace:")
print(penumpang)


# D. Memeriksa apakah Thompson ada di dalam list
print("\nD. Apakah Thompson ada di dalam daftar?")
print("Thompson" in penumpang)


# E. Mengurutkan nama berdasarkan abjad
penumpang.sort()

print("\nE. Daftar penumpang setelah diurutkan:")
print(penumpang)


# F. Menampilkan 6 penumpang menggunakan perulangan
print("\nF. Daftar 6 penumpang:")

for nama in penumpang:
    print(nama)


# G. Mengosongkan seluruh list
penumpang.clear()

print("\nG. Daftar penumpang setelah dikosongkan:")
print(penumpang)