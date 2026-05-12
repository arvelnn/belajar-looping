# Program Menghitung Rata-rata Suhu Harian

n = int(input("Masukkan jumlah hari pengamatan: "))

suhu_list = []

for i in range(1, n + 1):
    suhu = float(input(f"Masukkan suhu Hari ke-{i}: "))
    suhu_list.append(suhu)

total = sum(suhu_list)
rata_rata = total / n

print()
print(f"Data suhu harian: {suhu_list}")
print(f"Rata-rata suhu: {rata_rata:.1f}")