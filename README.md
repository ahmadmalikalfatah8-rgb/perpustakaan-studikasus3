# Project 3 Praktikum Pemrograman Dasar
# Program Manajemen Perpustakaan dengan Database

Anggota Kelompok :
- (K3525002) Daffa Radityatama 
- (K3525009) Khalifah Ayu Anjani 
- (K3525011) Nurul Hidayati 
- (K3525019) Ahmad Malik Al Fatah 
- (K3525025) Febri Ahmad Santoso 


Fitur Program :
- Tambah buku
- Cari buku berdasarkan kode
- Hapus buku berdasarkan kode
- Update data buku (kecuali kode)
- Pencatatan log transaksi (add, find, update, delete)
- Semua data disimpan dalam Database MySQL


Struktur File :
- main.py           | titik awal program, membuat objek, dan menjalankan aplikasi
- app.py            | menampilkan menu dan menerima input pengguna
- manager.py        | mengelola data buku (tambah, cari, hapus, update)
- buku.py           | merepresentasikan data satu buku
- log.py            | mencatat dan mengambil riwayat transaksi
- database.py       | menghubungkan ke MySQL dan menjalankan query
- config.example.py	| contoh konfigurasi database, disalin ke local menjadi config.py
- .gitignore        | mencegah file tertentu, seperti config.py, masuk ke Repo GitHub