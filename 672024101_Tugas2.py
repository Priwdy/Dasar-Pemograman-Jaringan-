import matplotlib.pyplot as plt  

# Inisialisasi Pendapatan Per Kategori
pendapatan_kategori = {
    "Makanan": 0,
    "Minuman": 0,
    "Lainnya": 0
}

total_pendapatan = 0

print("=== Program Kasir Toko ===")
print("Ketik 'selesai' Pada Nama Produk Jika Ingin Mengakhiri Input.\n")

# Input Transaksi
while True:
    nama = input("Masukkan Nama Produk: ")
    if nama.lower() in ["selesai", "exit"]:
        break
    
    kategori = input("Masukkan Kategori (Makanan/Minuman/Lainnya): ").capitalize()
    if kategori not in pendapatan_kategori:
        print("Kategori Tidak Valid, Otomatis Dimasukkan Ke Dalam 'Lainnya'.")
        kategori = "Lainnya"
    
    harga = float(input("Masukkan Harga Satuan Produk: "))
    jumlah = int(input("Masukkan Jumlah Terjual: "))

    # Hitung Subtotal Harga & Jumlah
    subtotal = harga * jumlah

    # Tentukan Diskon Yang Di Inginkan 
    if jumlah > 100:
        diskon = 0.20
    elif jumlah > 50:
        diskon = 0.10
    else:
        diskon = 0.0

    # Menghitung Total Setelah Diskon + Pajak 5%
    total_setelah_diskon = subtotal * (1 - diskon)
    total_transaksi = total_setelah_diskon * 1.05

    # Tambahkan Ke Kategori
    pendapatan_kategori[kategori] += total_transaksi
    total_pendapatan += total_transaksi

    print(f"Produk {nama} Berhasil Dicatat. "
          f"Total Transaksi (dengan diskon+pajak): Rp {total_transaksi:,.0f}\n")

# Laporan Akhir Transaksi 
print("\n=== Laporan Akhir Hari ===")
for kategori, pendapatan in pendapatan_kategori.items():
    print(f"Total Pendapatan {kategori}: Rp {pendapatan:,.0f}")

print(f"Total Pendapatan Keseluruhan: Rp {total_pendapatan:,.0f}")

# Kata - Kata Motivasi Dan Hasil Dari Transaksi (Total Pendapatan)
if total_pendapatan > 2_000_000:
    total_pendapatan += 100_000
    print("Selamat! Target Tercapai, Bonus Rp 100.000 Ditambahkan.")
    print(f"Total Akhir Setelah Bonus: Rp {total_pendapatan:,.0f}")

if total_pendapatan < 1_000_000:
    print("Jalani Hidup Yang Kamu Cintai")
else:
    print("Cintai Hidup Yang Kamu Jalani :3")

# Visualisasi Grafik Batang
plt.bar(pendapatan_kategori.keys(), pendapatan_kategori.values(), 
        color=['orange', 'blue', 'green'])
plt.title("Pendapatan Per Kategori Produk")
plt.xlabel("Kategori")
plt.ylabel("Total Pendapatan (Rp)")
plt.show()