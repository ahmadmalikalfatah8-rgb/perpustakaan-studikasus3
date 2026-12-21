from datetime import datetime


class Log:
    JENIS_VALID = ("add", "find", "update", "delete")

    def __init__(self, db):
        self.__db = db

    def catat(self, jenis_transaksi: str) -> bool:
        if jenis_transaksi not in self.JENIS_VALID:
            print(f"[ERROR] Jenis transaksi tidak valid: {jenis_transaksi}")
            return False

        waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        sql = (
            "INSERT INTO log (jenis_transaksi, waktu) "
            "VALUES (%s, %s)"
        )
        hasil = self.__db.execute(sql, (jenis_transaksi, waktu))
        return hasil is not None

    def tampilkan_log(self) -> list:
        sql = (
            "SELECT id, jenis_transaksi, waktu "
            "FROM log ORDER BY waktu DESC"
        )
        return self.__db.fetch_all(sql)
