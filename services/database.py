import json
import os


class Database:
    """Penyimpanan sederhana berbasis satu file JSON."""

    def __init__(self):
        folder = os.path.join(os.path.dirname(os.path.dirname(__file__)), "database")
        os.makedirs(folder, exist_ok=True)
        self.nama_database = os.path.join(folder, "pos_padang.json")

    def baca_data(self):
        if not os.path.exists(self.nama_database):
            return {
                "users": [], "menus": [],
                "tables": [
                    {"id": nomor, "nomor_meja": nomor, "status": "kosong"}
                    for nomor in range(1, 11)
                ],
                "orders": [], "order_details": [], "payments": [],
                "next_ids": {"users": 1, "menus": 1, "orders": 1,
                            "order_details": 1, "payments": 1}
            }
        with open(self.nama_database, "r", encoding="utf-8") as file:
            return json.load(file)

    def simpan_data(self, data):
        sementara = self.nama_database + ".tmp"
        with open(sementara, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=2)
        os.replace(sementara, self.nama_database)

    @staticmethod
    def sinkronkan_status_meja(data):
        meja_aktif = {
            pesanan.get("table_id")
            for pesanan in data["orders"]
            if pesanan.get("status") in ("menunggu", "diproses")
            and pesanan.get("table_id") is not None
        }
        berubah = False
        for meja in data["tables"]:
            status = "terisi" if meja["id"] in meja_aktif else "kosong"
            if meja.get("status") != status:
                meja["status"] = status
                berubah = True
        return berubah

    def buat_tabel(self):
        if not os.path.exists(self.nama_database):
            self.simpan_data(self.baca_data())

    def isi_data_meja(self):
        data = self.baca_data()
        nomor_ada = {meja["nomor_meja"] for meja in data["tables"]}
        for nomor in range(1, 11):
            if nomor not in nomor_ada:
                data["tables"].append({"id": nomor, "nomor_meja": nomor, "status": "kosong"})
        self.simpan_data(data)


db = Database()

if __name__ == "__main__":
    db.buat_tabel()
    db.isi_data_meja()
    print("Data JSON siap digunakan:", db.nama_database)
