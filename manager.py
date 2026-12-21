from buku import Buku


class Manager:
    def __init__(self, log):
        self.__data = {}
        self.__log = log

    def kode_sudah_ada(self, kode: str) -> bool:
        return kode in self.__data

    def tambah_buku(self, buku: Buku) -> bool:
        kode = buku.get_kode()
        if self.kode_sudah_ada(kode):
            return False
        self.__data[kode] = buku
        self.__log.catat("add")
        return True

    def cari_buku(self, kode: str):
        self.__log.catat("find")
        return self.__data.get(kode)

    def hapus_buku(self, kode: str) -> bool:
        if kode not in self.__data:
            return False
        del self.__data[kode]
        self.__log.catat("delete")
        return True

    def update_buku(self, kode: str, data_baru) -> bool:
        if kode not in self.__data:
            return False
        if isinstance(data_baru, Buku):
            self.__data[kode] = data_baru
        else:
            _, judul_lama, penulis_lama, penerbit_lama, tahun_lama = self.__data[kode].to_tuple()
            self.__data[kode] = Buku(
                kode,
                data_baru.get("judul", judul_lama),
                data_baru.get("penulis", penulis_lama),
                data_baru.get("penerbit", penerbit_lama),
                data_baru.get("tahun_terbit", tahun_lama),
            )
        self.__log.catat("update")
        return True

    def lihat_log(self) -> list:
        return self.__log.tampilkan_log()