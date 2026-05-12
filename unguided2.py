# Program Tabel Perkalian

n = int(input("Masukkan angka n: "))

for i in range(1, n + 1):
    for j in range(1, n + 1):
        print(f"{i * j:<8}", end="")
    print()