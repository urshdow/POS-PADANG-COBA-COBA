from services.database import Database


class PaymentService:

    def __init__(self):
        self.db = Database()

    def proses_pembayaran(
        self, pengguna, order_id,
        metode_pembayaran, jumlah_bayar
    ):

        if pengguna is None or pengguna.role != "penjual":
            print("Akses ditolak!")
            return False

        if metode_pembayaran != "tunai":
            print("Saat ini hanya pembayaran tunai yang tersedia!")
            return False

        if not isinstance(jumlah_bayar, int) or jumlah_bayar <= 0:
            print("Jumlah pembayaran tidak valid!")
            return False

        koneksi = self.db.connect()
        cursor = koneksi.cursor()

        try:
            # Mengunci transaksi selama proses pembayaran
            cursor.execute("BEGIN IMMEDIATE")

            cursor.execute("""
                SELECT total_harga, table_id, status
                FROM orders
                WHERE id = ?
            """, (order_id,))

            pesanan = cursor.fetchone()

            if pesanan is None:
                print("Pesanan tidak ditemukan!")
                return False

            total_tagihan = pesanan[0]
            table_id = pesanan[1]
            status = pesanan[2]

            if status != "selesai":
                print("Pesanan belum selesai!")
                return False

            # Mencegah pembayaran ganda
            cursor.execute("""
                SELECT id FROM payments
                WHERE order_id = ?
                AND status_pembayaran = 'berhasil'
            """, (order_id,))

            if cursor.fetchone():
                print("Pesanan sudah dibayar!")
                return False

            if metode_pembayaran == "tunai":
                if jumlah_bayar < total_tagihan:
                    print("Uang pembayaran belum mencukupi!")
                    return False

            elif metode_pembayaran == "qris":
                if jumlah_bayar != total_tagihan:
                    print("Nominal QRIS harus sesuai tagihan!")
                    return False

            kembalian = jumlah_bayar - total_tagihan

            # Menyimpan uang yang diterima
            cursor.execute("""
                INSERT INTO payments (
                    order_id,
                    metode_pembayaran,
                    jumlah_bayar,
                    status_pembayaran
                )
                VALUES (?, ?, ?, ?)
            """, (
                order_id,
                metode_pembayaran,
                jumlah_bayar,
                "berhasil"
            ))

            # Mengosongkan meja
            cursor.execute("""
                UPDATE tables
                SET status = 'kosong'
                WHERE id = ?
            """, (table_id,))

            koneksi.commit()

            hasil = {
                "total_tagihan": total_tagihan,
                "jumlah_bayar": jumlah_bayar,
                "kembalian": kembalian,
                "metode": metode_pembayaran
            }

            print("Pembayaran berhasil!")
            return hasil

        except Exception:
            koneksi.rollback()
            raise

        finally:
            koneksi.close()

    def ambil_laporan_pembayaran(self, pengguna):

        if pengguna is None or pengguna.role != "penjual":
            print("Akses ditolak!")
            return []

        koneksi = self.db.connect()
        cursor = koneksi.cursor()

        try:
            cursor.execute("""
                SELECT
                    payments.id,
                    payments.order_id,
                    users.nama,
                    payments.metode_pembayaran,
                    payments.jumlah_bayar,
                    payments.status_pembayaran,
                    orders.tanggal,
                    orders.total_harga

                FROM payments

                JOIN orders
                    ON payments.order_id = orders.id

                JOIN users
                    ON orders.user_id = users.id

                WHERE payments.status_pembayaran = 'berhasil'

                ORDER BY payments.id DESC
            """)

            return cursor.fetchall()

        finally:
            koneksi.close()