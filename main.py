# dictionary untuk menyimpan akun (username : password)
data_akun = {}
# dictionary untuk menyimpan data pemain (nama : skor)
data_pemain = {}

def sign_up():
    print("=== SIGN UP ===")
    username = input("Username: ")  
    password = input("Password: ") 

    data_akun[username] = password # menyimpan username dan password ke dictionary "data_akun"
    print("Akun berhasil dibuat, silakan login\n") # \n agar kelihatan lebih clean aja

def login():
    while True: # loop, selagi user gagal login, program akan meminta username dan password sampai benar. (menggunakan return)
        print("=== LOGIN ===")
        username = input("Username: ")
        password = input("Password: ")

        # mengecek apakah username ada dan password sesuai dengan yg tlah disimpan di "data_akun"
        if username in data_akun and data_akun[username] == password:
            print("Login berhasil\n")
            return # keluar dari fungsi login dan lanjut ke menu
        else:
            print("Login gagal, coba lagi\n")
            # setelah else (salah), akan loop lgi karena memakai "while true"

def menu():
    while True: # loop agar menu terus muncul sampai user keluar
        print("=== MENU ===")
        print("1. Tambah Pemain")
        print("2. Lihat Data Pemain")
        print("3. Update Skor Pemain")
        print("4. Hapus Pemain")
        print("5. Keluar")
        pilihan = input("\nPilih menu: ")

        # memanggil program sesuai pilihan
        if pilihan == "1":
            tambah_pemain()
        elif pilihan == "2":
            lihat_pemain()
        elif pilihan == "3":
            update_pemain()
        elif pilihan == "4":
            hapus_pemain()
        elif pilihan == "5":
            print("Program selesai")
            break # menghentikan program
        else:
            print("Menu tidak valid\n") # jika pilihan tidak ada. (akan di loop lagi)

def tambah_pemain():
    nama = input("\nNama pemain: ")  
    skor = int(input("Skor pemain (gunakan angka): ")) # menggunakan "int" agar skor yg di input harus menggunakan angka

    data_pemain[nama] = skor # menyimpan nama dan skor ke "data_skor"
    print("Data berhasil ditambahkan\n")

def lihat_pemain():
    if not data_pemain: # mengecek apakah dictionary kosong
        print("Belum ada data pemain\n") # jika ya, ini yg akan di output
    else: # jika tidak
        print("\n=== Data-Data Skor Pemain ==")
        # menampilkan semua data pemain
        for nama, skor in data_pemain.items():
            print(nama, ":", skor)
        print()

def update_pemain():
    nama = input("\nNama pemain yang ingin diupdate: ")
    if nama in data_pemain: # mengecek apakah nama pemain ada
        skor = int(input("Skor baru: "))
        data_pemain[nama] = skor # mengganti skor lama
        print("Data berhasil diupdate\n")
    else:
        print("Pemain tidak ditemukan\n")

def hapus_pemain():
    nama = input("\nNama pemain yang ingin dihapus: ")
    if nama in data_pemain: # mengecek apakah nama pemain ada
        del data_pemain[nama] # menghapus data dari "data_pemain"
        print("\nData berhasil dihapus\n")
    else:
        print("\nPemain tidak ditemukan\n")

# untuk memanggil semua program2 (sesuai urutan)
sign_up()
login()
menu()