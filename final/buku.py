class Buku:
    def __init__(self, kode_buku: str, judul: str, penulis: str,
                 penerbit: str, tahun_terbit: int):
        self.__kode_buku = kode_buku
        self.__judul = judul
        self.__penulis = penulis
        self.__penerbit = penerbit
        self.__tahun_terbit = tahun_terbit

    @property
    def kode_buku(self) -> str:
        return self.__kode_buku

    @property
    def judul(self) -> str:
        return self.__judul

    @property
    def penulis(self) -> str:
        return self.__penulis

    @property
    def penerbit(self) -> str:
        return self.__penerbit

    @property
    def tahun_terbit(self) -> int:
        return self.__tahun_terbit

    def get_kode(self) -> str:
        return self.__kode_buku

    def to_tuple(self) -> tuple:
        return (self.__kode_buku, self.__judul, self.__penulis,
                self.__penerbit, self.__tahun_terbit)

    @staticmethod
    def dari_baris(baris: dict) -> "Buku":
        return Buku(
            kode_buku=baris["kode_buku"],
            judul=baris["judul"],
            penulis=baris["penulis"],
            penerbit=baris["penerbit"],
            tahun_terbit=baris["tahun_terbit"],
        )

    def __str__(self) -> str:
        return (f"Kode Buku    : {self.__kode_buku}\n"
                f"Judul        : {self.__judul}\n"
                f"Penulis      : {self.__penulis}\n"
                f"Penerbit     : {self.__penerbit}\n"
                f"Tahun Terbit : {self.__tahun_terbit}")
