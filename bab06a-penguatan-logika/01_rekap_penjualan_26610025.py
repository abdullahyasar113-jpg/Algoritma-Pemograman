print("=== PROGRAM REKAP PENJUALAN ===")
n = int(input("jumlah hari: "))
if n <= 0:
    print("jumlah data harus lebih dari 0.")
else:
    total_penjualan = 0
    jumlah_tercapai = 0
    jumlah_belum = 0

    for i in range(1, n + 1):
        penjualan = int(input(f"penjualan hari ke-{i}: "))
        total_penjualan += penjualan

        if penjualan >= 100000:
            print("status: Target tercapai")
            jumlah_tercapai += 1
        else:
            print("status: Target belum tercapai")
            jumlah_belum += 1

    print("\nRekap:")
    print(f"Total Penjualan :   {total_penjualan}")
    print(f"Hari Tercapai   :   {jumlah_tercapai}")
    print(f"Hari Belum      :   {jumlah_belum}")

print("program selesai.")
