# input jumlah hari
x = int(input("Masukkan jumlah hari: "))

# perhitungan
tahun = x // 365
sisa_hari = x % 365

bulan = sisa_hari // 30
hari = sisa_hari % 30

# output
print("Hasil konversi:")
print("Tahun:", tahun)
print("Bulan:", bulan)
print("Hari:", hari)