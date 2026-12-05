from datetime import datetime
from services.database import Database


class OrderService:

    def __init__(self):
        self.db = Database()

    def ambil_meja_tersedia(self):

        koneksi = self.db.connect()
        cursor = koneksi.cursor()

        cursor.execute("""
            SELECT * FROM tables
            WHERE status = 'kosong'
        """)

        daftar_meja = cursor.fetchall()

        koneksi.close()

        return daftar_meja

    def buat_pesanan(self, pengguna, table_id, keranjang):

        # Memeriksa hak akses
        if pengguna is None or pengguna.role != "pembeli":
            print("Hanya pembeli yang boleh membuat pesanan!")
            return None

        if not keranjang:
            print("Keranjang masih kosong!")
            return None

        koneksi = self.db.connect()
        cursor = koneksi.cursor()

        try:

            # Memeriksa ketersediaan meja
            cursor.execute("""
                SELECT status FROM tables
                WHERE id = ?
            """, (table_id,))

            meja = cursor.fetchone()

            if meja is None or meja[0] != "kosong":
                print("Meja tidak tersedia!")
                return None

            total_harga = 0
            detail_pesanan = []

            # Menghitung total harga
            for menu_id, jumlah in keranjang.items():

                if jumlah <= 0:
                    print("Jumlah pesanan tidak valid!")
                    return None

                cursor.execute("""
                    SELECT harga FROM menus
                    WHERE id = ?
                """, (menu_id,))

                data_menu = cursor.fetchone()

                if data_menu is None:
                    print("Menu tidak ditemukan!")
                    return None

                harga = data_menu[0]
                subtotal = harga * jumlah

                total_harga += subtotal

                detail_pesanan.append(
                    (menu_id, jumlah, subtotal)
                )

            # Menyimpan pesanan utama
            tanggal = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            cursor.execute("""
                INSERT INTO orders
                (user_id, table_id, tanggal, total_harga, status)
                VALUES (?, ?, ?, ?, ?)
            """, (
                pengguna.id,
                table_id,
                tanggal,
                total_harga,
                "menunggu"
            ))

            order_id = cursor.lastrowid

            # Menyimpan detail pesanan
            for menu_id, jumlah, subtotal in detail_pesanan:

                cursor.execute("""
                    INSERT INTO order_details
                    (order_id, menu_id, jumlah, subtotal)
                    VALUES (?, ?, ?, ?)
                """, (
                    order_id,
                    menu_id,
                    jumlah,
                    subtotal
                ))

            # Mengubah status meja
            cursor.execute("""
                UPDATE tables
                SET status = 'terisi'
                WHERE id = ?
            """, (table_id,))

            koneksi.commit()

            print("Pesanan berhasil dibuat!")
            print("ID Pesanan:", order_id)
            print("Total Harga: Rp", total_harga)

            return order_id

        except Exception:
            koneksi.rollback()
            raise

        finally:
            koneksi.close()

    def ambil_semua_pesanan(self, pengguna):

        # Memeriksa hak akses penjual
        if pengguna is None or pengguna.role != "penjual":
            print("Akses ditolak! Hanya penjual yang boleh melihat pesanan.")
            return []

        koneksi = self.db.connect()
        cursor = koneksi.cursor()

        cursor.execute("""
            SELECT
                orders.id,
                users.nama,
                tables.nomor_meja,
                orders.tanggal,
                orders.total_harga,
                orders.status

            FROM orders

            JOIN users
            ON orders.user_id = users.id

            JOIN tables
            ON orders.table_id = tables.id

            ORDER BY orders.id DESC
        """)

        daftar_pesanan = cursor.fetchall()

        koneksi.close()

        return daftar_pesanan

    def ambil_pesanan_pembeli(self, pengguna):

        # Memeriksa hak akses
        if pengguna is None or pengguna.role != "pembeli":
            print("Akses ditolak! Hanya pembeli yang boleh melihat riwayat pesanan.")
            return []

        koneksi = self.db.connect()
        cursor = koneksi.cursor()

        cursor.execute("""
            SELECT
                orders.id,
                tables.nomor_meja,
                orders.tanggal,
                orders.total_harga,
                orders.status

            FROM orders

            JOIN tables
            ON orders.table_id = tables.id

            WHERE orders.user_id = ?

            ORDER BY orders.id DESC
        """, (pengguna.id,))

        daftar_pesanan = cursor.fetchall()

        koneksi.close()

        return daftar_pesanan

    def ambil_detail_pesanan(self, pengguna, order_id):

        # Memeriksa hak akses
        if pengguna is None or pengguna.role != "penjual":
            print("Akses ditolak! Hanya penjual yang boleh melihat detail pesanan.")
            return []

        koneksi = self.db.connect()
        cursor = koneksi.cursor()

        cursor.execute("""
            SELECT
                menus.nama_menu,
                order_details.jumlah,
                order_details.subtotal

            FROM order_details

            JOIN menus
            ON order_details.menu_id = menus.id

            WHERE order_details.order_id = ?
        """, (order_id,))

        detail_pesanan = cursor.fetchall()

        koneksi.close()

        return detail_pesanan
    def ubah_status_pesanan(self, pengguna, order_id, status_baru):

        # Memeriksa hak akses
        if pengguna is None or pengguna.role != "penjual":
            print("Akses ditolak! Hanya penjual yang boleh mengubah pesanan.")
            return False

        koneksi = self.db.connect()
        cursor = koneksi.cursor()

        # Mengambil status pesanan saat ini
        cursor.execute("""
            SELECT status FROM orders
            WHERE id = ?
        """, (order_id,))

        data_pesanan = cursor.fetchone()

        if data_pesanan is None:
            print("Pesanan tidak ditemukan!")
            koneksi.close()
            return False

        status_lama = data_pesanan[0]

        # Memeriksa urutan perubahan status
        if status_lama == "menunggu" and status_baru == "diproses":
            pass

        elif status_lama == "diproses" and status_baru == "selesai":
            pass

        else:
            print("Perubahan status tidak valid!")
            koneksi.close()
            return False

        # Memperbarui status pesanan
        cursor.execute("""
            UPDATE orders
            SET status = ?
            WHERE id = ?
        """, (status_baru, order_id))

        koneksi.commit()
        koneksi.close()

        print("Status pesanan berhasil diperbarui!")
        return True