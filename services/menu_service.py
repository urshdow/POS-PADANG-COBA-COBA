from services.database import Database


class MenuService:
    def __init__(self):
        self.db = Database()

    def _boleh_kelola_menu(self, pengguna):
        return pengguna is not None and pengguna.role == "penjual"

    @staticmethod
    def _baris(menu):
        return (menu["id"], menu["nama_menu"], menu["harga"], menu.get("deskripsi"), menu.get("kategori"))

    def tambah_menu(self, pengguna, nama_menu, harga, deskripsi, kategori):
        if not self._boleh_kelola_menu(pengguna):
            print("Akses ditolak! Hanya penjual yang boleh mengelola menu.")
            return False
        data = self.db.baca_data()
        menu_id = data["next_ids"]["menus"]
        data["menus"].append({"id": menu_id, "nama_menu": nama_menu, "harga": harga,
                              "deskripsi": deskripsi, "kategori": kategori})
        data["next_ids"]["menus"] += 1
        self.db.simpan_data(data)
        print("Menu berhasil ditambahkan!")
        return True

    def ambil_semua_menu(self):
        return [self._baris(menu) for menu in self.db.baca_data()["menus"]]

    def ubah_menu(self, pengguna, menu_id, nama_menu, harga, deskripsi, kategori):
        if not self._boleh_kelola_menu(pengguna):
            print("Akses ditolak! Hanya penjual yang boleh mengelola menu.")
            return False
        data = self.db.baca_data()
        menu = next((m for m in data["menus"] if m["id"] == menu_id), None)
        if menu is None:
            print("Menu tidak ditemukan!")
            return False
        menu.update(nama_menu=nama_menu, harga=harga, deskripsi=deskripsi, kategori=kategori)
        self.db.simpan_data(data)
        print("Menu berhasil diperbarui!")
        return True

    def hapus_menu(self, pengguna, menu_id):
        if not self._boleh_kelola_menu(pengguna):
            print("Akses ditolak! Hanya penjual yang boleh mengelola menu.")
            return False
        data = self.db.baca_data()
        if not any(m["id"] == menu_id for m in data["menus"]):
            print("Menu tidak ditemukan!")
            return False
        if any(d["menu_id"] == menu_id for d in data["order_details"]):
            raise ValueError("Menu sudah digunakan dalam pesanan.")
        data["menus"] = [m for m in data["menus"] if m["id"] != menu_id]
        self.db.simpan_data(data)
        print("Menu berhasil dihapus!")
        return True
