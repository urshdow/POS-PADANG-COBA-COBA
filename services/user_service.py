from services.database import Database


class UserService:

    def __init__(self):
        self.db = Database()

    def tambah_user(self, nama, username, password, role):

        koneksi = self.db.connect()
        cursor = koneksi.cursor()

        cursor.execute("""
            INSERT INTO users (nama, username, password, role)
            VALUES (?, ?, ?, ?)
        """, (nama, username, password, role))

        koneksi.commit()
        koneksi.close()

        print("Pengguna berhasil didaftarkan!")

    def ambil_semua_user(self):
        koneksi = self.db.connect()
        cursor = koneksi.cursor()

        cursor.execute("SELECT * FROM users")
        daftar_user = cursor.fetchall()

        koneksi.close()

        return daftar_user

    def login(self, username, password):
        koneksi = self.db.connect()
        cursor = koneksi.cursor()

        cursor.execute("""
            SELECT * FROM users
            WHERE username = ? AND password = ?
        """, (username, password))

        data_user = cursor.fetchone()

        koneksi.close()

        return data_user

    def ambil_user_berdasarkan_id(self, user_id):
        koneksi = self.db.connect()
        cursor = koneksi.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE id = ?",
            (user_id,)
        )

        data_user = cursor.fetchone()

        koneksi.close()

        return data_user