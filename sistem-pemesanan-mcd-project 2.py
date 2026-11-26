# sistem mesin pemesanan McD
# Self Ordering Kiosk
# 1. Raisha Aqila (16726033)
# 2. David Fernando Sitorus (16726134)
# 3. Nayaka Chesta Ahmada (16728190)
# 4. Sofia Anindita Maheswari (16726339)
# 5. Fairul Alif Zidandie (16726183)

#kamus

#menu = (burger              ===
#        ayam                ====
#        nasi                =====
#        nasi ayam           ======>str (string)
#        coca cola           ======>str (string)
#        air putih           =====
#        mcflurry            ====
#        kentang goreng      ===
#        )

#harga=int(integer)


# memilih opsi take away atau dine in, ini prosedur
def pilih_tipe_pesanan():
    # menampilkan opsi take away atau dine in (Sequence)
    print("selamat datang di McDonalds")
    print("silahkan pilih opsi pemesanan")
    print("1.take away")
    print("2.dine in")

    # pembeli memilih pesanan untuk di take away atau dine in (Kondisional)
    pilihan = input("Masukkan pilihan (1/2): ")
    no_meja = 0
    if pilihan == "1":
        print("Menu take away")
    elif pilihan == "2":
        # pembeli memasukkan nomor meja
        no_meja = int(input("masukkan nomor meja anda (1-30) : "))
        print(f"nomor meja {no_meja}")
    return pilihan, no_meja

# menampilkan daftar menu ( gabungan Sequence & Looping) ini prosedur
def tampilkan_menu(menu, harga):
    print("\nMenu McDonalds")
    for i in range(8):
        print(i + 1, menu[i], "- Rp", harga[i])

# memproses pesanan customer, ini fungsi
def proses_pesanan(menu, harga, nama_pesanan, jumlah_pesanan, subtotal_pesanan):
    total = 0 # penanda dan penyimpan total harga
    banyak_pesanan = 0  # Penanda buat array/list menu dan harga yang di loopingkan (yang dipilih oleh customer)
    tambah = "ya" # kondisi dimana ketika customer memilih "ya" maka sistem akan kembali kebagian pilih_menu (Looping)

    while tambah == "ya": # kondisi dimana ketika customer memilih "ya" maka sistem akan kembali kebagian pilih_menu (Looping)

        # pembeli memilih nomor menu dan jumlahnya (Sequence)
        pilih_menu = int(input("\npilih no menu yang ingin di pesan (1-8) : "))
        jumlah = int(input("masukkan jumlahnya : "))

        # sistem menghitung subtotal dan total (Sequence)
        subtotal = harga[pilih_menu - 1] * jumlah
        total = total + subtotal

        # Menyimpan data ke Array sebelum di tampilkan kedalam output (struk) 
        nama_pesanan[banyak_pesanan] = menu[pilih_menu - 1]
        jumlah_pesanan[banyak_pesanan] = jumlah
        subtotal_pesanan[banyak_pesanan] = subtotal

        # Menambah hitungan berapa jenis menu yang sudah dipesan
        banyak_pesanan = banyak_pesanan + 1

        print(f"{menu[pilih_menu - 1]} x {jumlah} = Rp {subtotal}")
        print(f"Total sementara : Rp {total}")

        # customer menginput apakah mau tambah pesanan atau tidak (Looping)
        tambah = input("Apakah mau tambah pesanan? (ya/tidak) : ")

    return total, banyak_pesanan

# menghitung diskon untuk pembelian di atas 100k, (kondisional) ini fungsi
def hitung_diskon(total):
    if total > 100000:
        diskon = int(total * 0.10) # diskon 10%
    else:
        diskon = 0
    total_akhir = total - diskon
    return diskon, total_akhir

#menghitung jumlah kembalian yang harus diberikan (kita asumsikan pembayaran menggunakan tunai), ini fungsi
def bayar(total_akhir):
    print(f"\nTotal yang harus dibayar : Rp {total_akhir}")
    bayar_tunai = int(input("Masukkan nominal uang tunai : Rp "))

#Looping jika uang yang dimasukkan kurang dari total_akhir
    while bayar_tunai < total_akhir:
        print("Uang tunai kurang! Silakan masukkan nominal yang cukup.")
        bayar_tunai = int(input("Masukkan nominal uang tunai : Rp "))

    kembalian = bayar_tunai - total_akhir
    return bayar_tunai, kembalian

#mencetak struk pembayaran ini prosedur
def cetak_struk(pilihan, no_meja, nama_pesanan, jumlah_pesanan, subtotal_pesanan, banyak_pesanan, diskon, total_akhir):
    # MENAMPILKAN STRUK PEMBAYARAN
    print("\n==============================       =   =    ====        =   ===   ===")
    print("       STRUK PEMBAYARAN              = =        ==        =    =    =  =")
    print("==============================       =   =    ====        =    =    === ")

    # menampilkan tipe pemesanan di struk (kondisional)
    if pilihan == "1":
        print("Tipe Pesanan : Take Away")
    elif pilihan == "2":
        print(f"Tipe Pesanan : Dine In (Meja {no_meja})")

    print("\nRincian Pesanan:")

    # Looping untuk mencetak Array dari pesanan dari indeks 0 sampai banyak_pesanan - 1
    for i in range(banyak_pesanan):
        print(
            f"{i + 1}. {nama_pesanan[i]} x {jumlah_pesanan[i]} = Rp {subtotal_pesanan[i]}"
        )

    print("------------------------------")
    print(f"Diskon : Rp {diskon}")
    print(f"Total pembayaran : Rp {total_akhir}")
    print(f"total pembauyaran tunai = Rp {bayar_tunai}")
    print(f"kembalian = Rp {kembalian}")
    print("==============================")
    print("Terima kasih telah memesan di McD!")




# daftar list menu dan harga yang ada di McD (Array)
menu = (
    "burger",
    "ayam",
    "nasi",
    "nasi_ayam",
    "coca_cola",
    "air_putih",
    "kentang_goreng",
    "mcflurry",
)
harga = (20000, 
         15000, 
         5000, 
         18000, 
         8000, 
         4000, 
         13500, 
         10000)

#digunakan untuk menampung loopingan dari menu tambahan (array) (maks 50)
nama_pesanan = [""] * 50
jumlah_pesanan = [0] * 50
subtotal_pesanan = [0] * 50

# Pemanggilan seluruh subprogram secara berurutan, ini merupakan program utama (sequence, karena berurutan)
pilihan, no_meja = pilih_tipe_pesanan()
tampilkan_menu(menu, harga)
total, banyak_pesanan = proses_pesanan(menu, harga, nama_pesanan, jumlah_pesanan, subtotal_pesanan)
diskon, total_akhir = hitung_diskon(total)
bayar_tunai, kembalian = bayar(total_akhir)
cetak_struk(pilihan, no_meja, nama_pesanan, jumlah_pesanan, subtotal_pesanan, banyak_pesanan, diskon, total_akhir)
