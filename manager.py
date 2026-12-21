from buku import Buku


class Manager:
    def __init__(self, db, log):
        self.__db = db
        self.__log = log

    def kode_sudah_ada(self, kode: str) -> bool:
        hasil = self.__db.fetch_one(
            "SELECT 1 FROM buku WHERE kode_buku = %s", (kode,)
        )
        return hasil is not None

    def tambah_buku(self, buku: Buku) -> bool:
        if self.kode_sudah_ada(buku.get_kode()):
            return False
        hasil = self.__db.execute(
            "INSERT INTO buku (kode_buku, judul, penulis, penerbit, tahun_terbit) "
            "VALUES (%s, %s, %s, %s, %s)",
            buku.to_tuple(),
        )
        if hasil is None:
            return False
        self.__log.catat("add")
        return True

    def cari_buku(self, kode: str):
        baris = self.__db.fetch_one(
            "SELECT kode_buku, judul, penulis, penerbit, tahun_terbit "
            "FROM buku WHERE kode_buku = %s",
            (kode,),
        )
        self.__log.catat("find")
        if baris is None:
            return None
        return Buku.dari_baris(baris)

    def hapus_buku(self, kode: str) -> bool:
        jumlah = self.__db.execute(
            "DELETE FROM buku WHERE kode_buku = %s", (kode,)
        )
        if not jumlah:
            return False
        self.__log.catat("delete")
        return True

    def update_buku(self, kode: str, data_baru) -> bool:
        if not self.kode_sudah_ada(kode):
            return False
        if isinstance(data_baru, Buku):
            params = data_baru.to_tuple()[1:] + (kode,)
        else:
            params = (
                data_baru["judul"],
                data_baru["penulis"],
                data_baru["penerbit"],
                data_baru["tahun_terbit"],
                kode,
            )
        hasil = self.__db.execute(
            "UPDATE buku SET judul = %s, penulis = %s, penerbit = %s, "
            "tahun_terbit = %s WHERE kode_buku = %s",
            params,
        )
        if hasil is None:
            return False
        self.__log.catat("update")
        return True

    def lihat_log(self) -> list:
        return self.__log.tampilkan_log()