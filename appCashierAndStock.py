from prettytable import PrettyTable

# ===== DATA AWAL =====
data_awal = [
    ["Tire", 20, 750000],
    ["ACCU", 10, 1200000],
    ["Bumper", 5, 2000000],
    ["Velg", 12, 1500000],
    ["Oil", 50, 85000],
    ["Clip", 100, 5000]
]

data = [row[:] for row in data_awal]


# ===== TAMPILKAN TABEL =====
def tampil_tabel():
    table = PrettyTable(["Sparepart", "Stok", "Harga"])
    for item in data:
        table.add_row(item)
    print(table)


# ===== TAMBAH DATA =====
def tambah_sparepart():
    while True:
        tampil_tabel()
        print("\n--- Tambah Sparepart ---")
        nama = input("Nama sparepart: ")

        try:
            stok = int(input("Stok: "))
            harga = int(input("Harga: "))
            data.append([nama, stok, harga])
            print("Data berhasil ditambahkan!")
        except ValueError:
            print("Input stok & harga harus angka!")

        lagi = input("Tambah lagi? (y/n): ")
        if lagi.lower() != "y":
            break


# ===== UPDATE DATA =====
def update_sparepart():
    while True:
        tampil_tabel()
        nama = input("\nNama sparepart yang ingin diupdate: ")

        for item in data:
            if item[0].lower() == nama.lower():
                print("Data ditemukan!")
                try:
                    item[1] = int(input("Stok baru: "))
                    item[2] = int(input("Harga baru: "))
                    print("Data berhasil diupdate!")
                except ValueError:
                    print("Input harus angka!")
                break
        else:
            print("Sparepart tidak ditemukan!")

        lagi = input("Update lagi? (y/n): ")
        if lagi.lower() != "y":
            break


# ===== STOK MASUK =====
def stok_masuk():
    while True:
        tampil_tabel()
        nama = input("Nama sparepart: ")

        for item in data:
            if item[0].lower() == nama.lower():
                try:
                    jumlah = int(input("Jumlah stok masuk: "))
                    if jumlah > 0:
                        item[1] += jumlah
                        print("Stok berhasil ditambahkan!")
                    else:
                        print("Jumlah harus > 0")
                except ValueError:
                    print("Input harus angka!")
                break
        else:
            print("Sparepart tidak ditemukan!")

        lagi = input("Tambah stok lagi? (y/n): ")
        if lagi.lower() != "y":
            break


# ===== STOK KELUAR =====
def stok_keluar():
    while True:
        tampil_tabel()
        nama = input("Nama sparepart: ")

        for item in data:
            if item[0].lower() == nama.lower():
                try:
                    jumlah = int(input("Jumlah stok keluar: "))
                    if jumlah > item[1]:
                        print("Stok tidak mencukupi!")
                    elif jumlah <= 0:
                        print("Jumlah harus > 0")
                    else:
                        item[1] -= jumlah
                        print("Stok berhasil dikurangi!")
                except ValueError:
                    print("Input harus angka!")
                break
        else:
            print("Sparepart tidak ditemukan!")

        lagi = input("Kurangi stok lagi? (y/n): ")
        if lagi.lower() != "y":
            break


# ===== KASIR =====
def kasir():
    while True:
        tampil_tabel()
        nama = input("Pilih sparepart: ")

        for item in data:
            if item[0].lower() == nama.lower():
                try:
                    qty = int(input("Jumlah beli: "))
                    if qty > item[1]:
                        print("Stok tidak cukup!")
                    elif qty <= 0:
                        print("Jumlah tidak valid!")
                    else:
                        total = qty * item[2]
                        print(f"Total bayar: Rp {total}")
                        bayar = int(input("Uang bayar: Rp "))
                        if bayar >= total:
                            item[1] -= qty
                            print(f"Kembalian: Rp {bayar - total}")
                            print("Transaksi berhasil!")
                        else:
                            print("Uang tidak cukup!")
                except ValueError:
                    print("Input harus angka!")
                break
        else:
            print("Sparepart tidak ditemukan!")

        lagi = input("Transaksi lagi? (y/n): ")
        if lagi.lower() != "y":
            break


# ===== HAPUS DATA =====
def hapus_sparepart():
    while True:
        tampil_tabel()
        nama = input("Nama sparepart yang ingin dihapus: ")

        for item in data:
            if item[0].lower() == nama.lower():
                konfirmasi = input("Yakin hapus? (y/n): ")
                if konfirmasi.lower() == "y":
                    data.remove(item)
                    print("Data berhasil dihapus!")
                else:
                    print("Penghapusan dibatalkan.")
                break
        else:
            print("Sparepart tidak ditemukan!")

        lagi = input("Hapus lagi? (y/n): ")
        if lagi.lower() != "y":
            break


# ===== MENU UTAMA =====
while True:
    print("\n=== SISTEM SPAREPART BENGKEL ===")
    print("1. Lihat Data")
    print("2. Tambah Data")
    print("3. Update Data")
    print("4. Stok Masuk")
    print("5. Stok Keluar")
    print("6. Kasir")
    print("7. Hapus Data")
    print("0. Keluar")

    menu = input("Pilih menu: ")

    if menu == "1":
        tampil_tabel()
    elif menu == "2":
        tambah_sparepart()
    elif menu == "3":
        update_sparepart()
    elif menu == "4":
        stok_masuk()
    elif menu == "5":
        stok_keluar()
    elif menu == "6":
        kasir()
    elif menu == "7":
        hapus_sparepart()
    elif menu == "0":
        print("Program selesai.")
        break
    else:
        print("Menu tidak tersedia!")