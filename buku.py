class Buku:
    def __init__(self, kode_buku: str, judul: str, penulis: str,
                 penerbit: str, tahun_terbit: int):
        self.__kode_buku = kode_buku
        self.__judul = judul
        self.__penulis = penulis
        self.__penerbit = penerbit
        self.__tahun_terbit = tahun_terbit

    def get_kode(self) -> str:
        return self.__kode_buku

    def to_tuple(self) -> tuple:
        return (self.__kode_buku, self.__judul, self.__penulis,
                self.__penerbit, self.__tahun_terbit)

    @staticmethod
    def dari_baris(baris: tuple) -> "Buku":
        return Buku(*baris)

    def __str__(self) -> str:
        return (f"Kode Buku    : {self.__kode_buku}\n"
                f"Judul        : {self.__judul}\n"
                f"Penulis      : {self.__penulis}\n"
                f"Penerbit     : {self.__penerbit}\n"
                f"Tahun Terbit : {self.__tahun_terbit}")