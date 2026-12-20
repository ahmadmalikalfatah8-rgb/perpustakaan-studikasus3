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
        self.__db.execute(
            "INSERT INTO buku (kode_buku, judul, penulis, penerbit, tahun_terbit) "
            "VALUES (%s, %s, %s, %s, %s)",
            buku.to_tuple(),
        )
        self.__log.catat("add")
        return True