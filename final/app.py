from buku import Buku
from config import DB_CONFIG
from database import Database
from log import Log
from manager import Manager


class App:
    def __init__(self):
        self.database = Database(DB_CONFIG)
        self.log = Log(self.database)
        self.manager = Manager(self.database, self.log)

    def jalankan(self):
        if not self.database.connect():
            print("Aplikasi berhenti karena gagal terhubung ke database.")
            return

        try:
            while True:
                self.tampilkan_menu()
                pilihan = input("Pilih menu (1-6): ").strip()

                if pilihan == "1":
                    self.menu_tambah_buku()
                elif pilihan == "2":
                    self.menu_cari_buku()
                elif pilihan == "3":
                    self.menu_hapus_buku()
                elif pilihan == "4":
                    self.menu_update_buku()
                elif pilihan == "5":
                    self.menu_lihat_log()
                elif pilihan == "6":
                    print("Terima kasih telah menggunakan aplikasi ini.")
                    break
                else:
                    print("Pilihan tidak valid. Silakan coba lagi.")
        finally:
            self.database.close()

    def tampilkan_menu(self):
        print("\n=== Aplikasi Perpustakaan ===")
        print("1. Tambah Buku")
        print("2. Cari Buku")
        print("3. Hapus Buku")
        print("4. Update Buku")
        print("5. Lihat Log")
        print("6. Keluar")

    def menu_tambah_buku(self):
        print("\n=== Tambah Buku ===")
        kode_buku = input("Masukkan kode buku: ").strip()
        judul = input("Masukkan judul buku: ").strip()
        penulis = input("Masukkan penulis buku: ").strip()
        penerbit = input("Masukkan penerbit buku: ").strip()
        tahun_input = input("Masukkan tahun terbit buku: ").strip()

        try:
            tahun_terbit = int(tahun_input)
        except ValueError:
            print("Tahun terbit harus berupa angka.")
            return

        buku = Buku(kode_buku, judul, penulis, penerbit, tahun_terbit)
        if self.manager.tambah_buku(buku):
            print("Buku berhasil ditambahkan.")
        else:
            print("Gagal menambahkan buku (kode buku mungkin sudah ada).")

    def menu_cari_buku(self):
        print("\n=== Cari Buku ===")
        kode_buku = input("Masukkan kode buku: ").strip()
        buku = self.manager.cari_buku(kode_buku)
        if buku:
            print(f"Kode Buku    : {buku.kode_buku}")
            print(f"Judul        : {buku.judul}")
            print(f"Penulis      : {buku.penulis}")
            print(f"Penerbit     : {buku.penerbit}")
            print(f"Tahun Terbit : {buku.tahun_terbit}")
        else:
            print("Buku tidak ditemukan.")

    def menu_hapus_buku(self):
        print("\n=== Hapus Buku ===")
        kode_buku = input("Masukkan kode buku: ").strip()

        if self.manager.hapus_buku(kode_buku):
            print("Buku berhasil dihapus.")
        else:
            print("Buku tidak ditemukan, gagal dihapus.")

    def menu_update_buku(self):
        print("\n=== Update Buku ===")
        kode_buku = input("Masukkan kode buku: ").strip()
        buku = self.manager.cari_buku(kode_buku)
        if not buku:
            print("Buku tidak ditemukan.")
            return

        print("Masukkan data baru (kosongkan jika tidak ingin mengubah):")
        judul = input(f"Judul ({buku.judul}): ").strip() or buku.judul
        penulis = input(f"Penulis ({buku.penulis}): ").strip() or buku.penulis
        penerbit = input(f"Penerbit ({buku.penerbit}): ").strip() or buku.penerbit
        tahun_input = input(f"Tahun Terbit ({buku.tahun_terbit}): ").strip()

        if tahun_input:
            try:
                tahun_terbit = int(tahun_input)
            except ValueError:
                print("Tahun terbit harus berupa angka.")
                return
        else:
            tahun_terbit = buku.tahun_terbit

        buku_baru = Buku(kode_buku, judul, penulis, penerbit, tahun_terbit)
        if self.manager.update_buku(kode_buku, buku_baru):
            print("Buku berhasil diupdate.")
        else:
            print("Gagal mengupdate buku.")

    def menu_lihat_log(self):
        print("\n=== Log Aktivitas ===")
        daftar_log = self.manager.lihat_log()
        if not daftar_log:
            print("Belum ada log aktivitas.")
            return
        for item in daftar_log:
            print(f"[{item['waktu']}] ({item['id']}) {item['jenis_transaksi']}")
