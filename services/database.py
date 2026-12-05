import sqlite3
import os


class Database:

    def __init__(self):

        # Menentukan lokasi folder database
        folder = os.path.join(
            os.path.dirname(os.path.dirname(__file__)),
            "database"
        )

        # Membuat folder jika belum tersedia
        os.makedirs(folder, exist_ok=True)

        # Menentukan lokasi file database
        self.nama_database = os.path.join(
            folder,
            "pos_padang.db"
        )

    def connect(self):

        koneksi = sqlite3.connect(self.nama_database)

        # Mengaktifkan foreign key
        koneksi.execute("PRAGMA foreign_keys = ON")

        return koneksi

    def buat_tabel(self):

        koneksi = self.connect()
        cursor = koneksi.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nama TEXT NOT NULL,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                role TEXT NOT NULL
            )
        """)


        print("Tabel users berhasil dibuat!")

        # Membuat tabel menus
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS menus (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nama_menu TEXT NOT NULL,
                harga INTEGER NOT NULL,
                deskripsi TEXT,
                kategori TEXT
            )
        """)

        print("Tabel menus berhasil dibuat!")

        # Membuat tabel tables
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tables (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nomor_meja INTEGER UNIQUE NOT NULL,
                status TEXT NOT NULL DEFAULT 'kosong'
            )
        """)

        print("Tabel tables berhasil dibuat!")

        # Membuat tabel orders
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                table_id INTEGER NOT NULL,
                tanggal TEXT NOT NULL,
                total_harga INTEGER NOT NULL,
                status TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(id),
                FOREIGN KEY (table_id) REFERENCES tables(id)
            )
        """)

        print("Tabel orders berhasil dibuat!")

        # Membuat tabel order_details
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS order_details (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id INTEGER NOT NULL,
                menu_id INTEGER NOT NULL,
                jumlah INTEGER NOT NULL,
                subtotal INTEGER NOT NULL,
                FOREIGN KEY (order_id) REFERENCES orders(id),
                FOREIGN KEY (menu_id) REFERENCES menus(id)
            )
        """)

        print("Tabel order_details berhasil dibuat!")

        # Membuat tabel payments
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS payments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                order_id INTEGER NOT NULL,
                metode_pembayaran TEXT NOT NULL,
                jumlah_bayar INTEGER NOT NULL,
                status_pembayaran TEXT NOT NULL,
                FOREIGN KEY (order_id) REFERENCES orders(id)
            )
        """)

        print("Tabel payments berhasil dibuat!")

        koneksi.commit()
        koneksi.close()

    def isi_data_meja(self):
        koneksi = self.connect()
        cursor = koneksi.cursor()

        for nomor in range(1, 11):
            cursor.execute("""
                INSERT OR IGNORE INTO tables (nomor_meja)
                VALUES (?)
            """, (nomor,))

        koneksi.commit()
        koneksi.close()

        print("10 meja berhasil ditambahkan!")

# Membuat objek database
db = Database()


# Menguji koneksi
if __name__ == "__main__":

    # Membuat semua tabel
    db.buat_tabel()
    db.isi_data_meja()

    koneksi = db.connect()