n = int(input("Masukkan jumlah data: "))

angka = []
for i in range(1, n + 1):
    nilai = int(input(f"Masukkan angka ke-{i}: "))
    angka.append(nilai)

terbesar = angka[0]
for i in range(1, n):
    if angka[i] > terbesar:
        terbesar = angka[i]

print("Nilai terbesar:", terbesar)