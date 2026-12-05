from services.database import Database


class PaymentService:
    def __init__(self):
        self.db = Database()

    def proses_pembayaran(self, pengguna, order_id, metode_pembayaran, jumlah_bayar):
        if pengguna is None or pengguna.role != "penjual":
            print("Akses ditolak!")
            return False
        if metode_pembayaran != "tunai":
            print("Saat ini hanya pembayaran tunai yang tersedia!")
            return False
        if not isinstance(jumlah_bayar, int) or jumlah_bayar <= 0:
            print("Jumlah pembayaran tidak valid!")
            return False
        data = self.db.baca_data()
        pesanan = next((o for o in data["orders"] if o["id"] == order_id), None)
        if pesanan is None:
            print("Pesanan tidak ditemukan!")
            return False
        if pesanan["status"] != "selesai":
            print("Pesanan belum selesai!")
            return False
        if any(p["order_id"] == order_id and p["status_pembayaran"] == "berhasil"
               for p in data["payments"]):
            print("Pesanan sudah dibayar!")
            return False
        if jumlah_bayar < pesanan["total_harga"]:
            print("Uang pembayaran belum mencukupi!")
            return False
        kembalian = jumlah_bayar - pesanan["total_harga"]
        payment_id = data["next_ids"]["payments"]
        data["next_ids"]["payments"] += 1
        data["payments"].append({"id": payment_id, "order_id": order_id,
                                 "metode_pembayaran": metode_pembayaran,
                                 "jumlah_bayar": jumlah_bayar, "status_pembayaran": "berhasil"})
        meja = next((m for m in data["tables"] if m["id"] == pesanan["table_id"]), None)
        if meja is not None:
            meja["status"] = "kosong"
        self.db.simpan_data(data)
        hasil = {"total_tagihan": pesanan["total_harga"], "jumlah_bayar": jumlah_bayar,
                 "kembalian": kembalian, "metode": metode_pembayaran}
        print("Pembayaran berhasil!")
        return hasil

    def ambil_laporan_pembayaran(self, pengguna):
        if pengguna is None or pengguna.role != "penjual":
            print("Akses ditolak!")
            return []
        data = self.db.baca_data()
        orders = {o["id"]: o for o in data["orders"]}
        users = {u["id"]: u for u in data["users"]}
        rows = []
        for payment in data["payments"]:
            order = orders.get(payment["order_id"])
            user = users.get(order["user_id"]) if order else None
            if payment["status_pembayaran"] == "berhasil" and order and user:
                rows.append((payment["id"], payment["order_id"], user["nama"],
                             payment["metode_pembayaran"], payment["jumlah_bayar"],
                             payment["status_pembayaran"], order["tanggal"], order["total_harga"]))
        return sorted(rows, reverse=True, key=lambda row: row[0])
