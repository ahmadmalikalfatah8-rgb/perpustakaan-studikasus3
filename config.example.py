"""Contoh konfigurasi koneksi database.

CARA PAKAI (di tiap PC):
  1. Salin file ini menjadi  config.py
  2. Isi nilai yang bertanda >>> GANTI
  3. JANGAN commit config.py ke GitHub (sudah ada di .gitignore)
"""

DB_CONFIG = {
    # >>> GANTI: IP Tailscale PC server (100.x.x.x) jika client-server.
    "host": "100.x.x.x",
    "port": 3306,
    # >>> GANTI: user yang dibuat di server (lihat setup_user.sql)
    "user": "kelompok",
    # >>> GANTI: password yang ditentukan anggota server di setup_user.sql
    "password": "ISI_PASSWORD",
    "database": "perpustakaan",
    "connection_timeout": 5,
}
