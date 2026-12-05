from services.database import Database


class MenuService:

    def __init__(self):
        self.db = Database()

    # Memeriksa hak akses
    def _boleh_kelola_menu(self, pengguna):

        if pengguna is None:
            return False

        return pengguna.role == "penjual"

    # Menambahkan menu
    def tambah_menu(self, pengguna, nama_menu, harga, deskripsi, kategori):

        if not self._boleh_kelola_menu(pengguna):
            print("Akses ditolak! Hanya penjual yang boleh mengelola menu.")
            return False

        koneksi = self.db.connect()
        cursor = koneksi.cursor()

        cursor.execute("""
            INSERT INTO menus (nama_menu, harga, deskripsi, kategori)
            VALUES (?, ?, ?, ?)
        """, (nama_menu, harga, deskripsi, kategori))

        koneksi.commit()
        koneksi.close()

        print("Menu berhasil ditambahkan!")
        return True

    # Menampilkan semua menu
    def ambil_semua_menu(self):

        koneksi = self.db.connect()
        cursor = koneksi.cursor()

        cursor.execute("SELECT * FROM menus")
        daftar_menu = cursor.fetchall()

        koneksi.close()

        return daftar_menu

    # Mengubah menu
    def ubah_menu(self, pengguna, menu_id, nama_menu, harga, deskripsi, kategori):

        if not self._boleh_kelola_menu(pengguna):
            print("Akses ditolak! Hanya penjual yang boleh mengelola menu.")
            return False

        koneksi = self.db.connect()
        cursor = koneksi.cursor()

        cursor.execute("""
            UPDATE menus
            SET nama_menu = ?,
                harga = ?,
                deskripsi = ?,
                kategori = ?
            WHERE id = ?
        """, (nama_menu, harga, deskripsi, kategori, menu_id))

        koneksi.commit()
        berhasil = cursor.rowcount > 0
        koneksi.close()

        if berhasil:
            print("Menu berhasil diperbarui!")
        else:
            print("Menu tidak ditemukan!")

        return berhasil

    # Menghapus menu
    def hapus_menu(self, pengguna, menu_id):

        if not self._boleh_kelola_menu(pengguna):
            print("Akses ditolak! Hanya penjual yang boleh mengelola menu.")
            return False

        koneksi = self.db.connect()
        cursor = koneksi.cursor()

        cursor.execute("""
            DELETE FROM menus
            WHERE id = ?
        """, (menu_id,))

        koneksi.commit()
        berhasil = cursor.rowcount > 0
        koneksi.close()

        if berhasil:
            print("Menu berhasil dihapus!")
        else:
            print("Menu tidak ditemukan!")

        return berhasil