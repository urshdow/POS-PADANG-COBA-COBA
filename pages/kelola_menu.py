import flet as ft

from services.menu_service import MenuService


def tampilkan_kelola_menu(page, pengguna):

    menu_service = MenuService()

    # Form input
    id_menu = ft.TextField(
        label="ID Menu",
        width=300,
        read_only=True
    )

    nama_menu = ft.TextField(
        label="Nama Menu",
        width=300
    )

    harga = ft.TextField(
        label="Harga",
        width=300
    )

    deskripsi = ft.TextField(
        label="Deskripsi",
        width=300
    )

    kategori = ft.TextField(
        label="Kategori",
        width=300
    )

    pesan = ft.Text()

    daftar_menu = ft.Column(spacing=10)

    def format_rupiah(angka):
        return f"Rp{angka:,}".replace(",", ".")

    # Memilih menu untuk diedit atau dihapus
    def pilih_menu(menu_id, nama, harga_menu, deskripsi_menu, kategori_menu):

        id_menu.value = str(menu_id)
        nama_menu.value = nama
        harga.value = str(harga_menu)
        deskripsi.value = deskripsi_menu or ""
        kategori.value = kategori_menu or ""

        pesan.value = f"Menu ID {menu_id} dipilih."

        page.update()

    # Mengosongkan form
    def reset_form(e=None):

        id_menu.value = ""
        nama_menu.value = ""
        harga.value = ""
        deskripsi.value = ""
        kategori.value = ""

        pesan.value = ""

        page.update()

    # Menampilkan daftar menu
    def perbarui_daftar():

        daftar_menu.controls.clear()

        data_menu = menu_service.ambil_semua_menu()

        if not data_menu:
            daftar_menu.controls.append(
                ft.Text("Belum ada menu.")
            )

        for data in data_menu:

            menu_id = data[0]
            nama = data[1]
            harga_menu = data[2]
            deskripsi_menu = data[3]
            kategori_menu = data[4]

            daftar_menu.controls.append(
                ft.Card(
                    content=ft.Container(
                        padding=15,
                        content=ft.Column(
                            controls=[
                                ft.Text(
                                    nama,
                                    size=18,
                                    weight=ft.FontWeight.BOLD
                                ),

                                ft.Text(f"ID: {menu_id}"),

                                ft.Text(
                                    f"Harga: {format_rupiah(harga_menu)}"
                                ),

                                ft.Text(
                                    f"Kategori: {kategori_menu}"
                                ),

                                ft.Text(
                                    deskripsi_menu or "Tidak ada deskripsi"
                                ),

                                ft.Button(
                                    "Pilih Menu",
                                    on_click=lambda e,
                                    mid=menu_id,
                                    n=nama,
                                    h=harga_menu,
                                    d=deskripsi_menu,
                                    k=kategori_menu:
                                    pilih_menu(mid, n, h, d, k)
                                )
                            ],
                            spacing=8
                        )
                    )
                )
            )

        page.update()

    # Menambahkan menu
    def tambah(e):

        try:
            if not nama_menu.value.strip():
                pesan.value = "Nama menu wajib diisi!"

            elif not harga.value.strip() or int(harga.value) <= 0:
                pesan.value = "Harga harus berupa angka positif!"

            elif not kategori.value.strip():
                pesan.value = "Kategori wajib diisi!"

            else:
                berhasil = menu_service.tambah_menu(
                    pengguna,
                    nama_menu.value.strip(),
                    int(harga.value),
                    deskripsi.value.strip(),
                    kategori.value.strip()
                )

                if berhasil is False:
                    pesan.value = "Menu gagal ditambahkan!"
                else:
                    pesan.value = "Menu berhasil ditambahkan!"
                    reset_form()

                    perbarui_daftar()

        except ValueError:
            pesan.value = "Harga harus berupa angka!"

        page.update()

    # Mengubah menu
    def ubah(e):

        try:
            if not id_menu.value:
                pesan.value = "Pilih menu terlebih dahulu!"

            elif not nama_menu.value.strip():
                pesan.value = "Nama menu wajib diisi!"

            elif not harga.value.strip() or int(harga.value) <= 0:
                pesan.value = "Harga harus berupa angka positif!"

            elif not kategori.value.strip():
                pesan.value = "Kategori wajib diisi!"

            else:
                berhasil = menu_service.ubah_menu(
                    pengguna,
                    int(id_menu.value),
                    nama_menu.value.strip(),
                    int(harga.value),
                    deskripsi.value.strip(),
                    kategori.value.strip()
                )

                if berhasil:
                    pesan.value = "Menu berhasil diperbarui!"
                    reset_form()
                    perbarui_daftar()
                else:
                    pesan.value = "Menu tidak ditemukan atau gagal diubah!"

        except ValueError:
            pesan.value = "Harga atau ID menu tidak valid!"

        page.update()

    # Menghapus menu
    def hapus(e):

        if not id_menu.value:
            pesan.value = "Pilih menu yang ingin dihapus!"
            page.update()
            return

        menu_id = int(id_menu.value)
        nama = nama_menu.value

        def batal(e):
            page.pop_dialog()

        def konfirmasi_hapus(e):

            page.pop_dialog()

            try:
                berhasil = menu_service.hapus_menu(
                    pengguna,
                    menu_id
                )

                if berhasil:
                    pesan.value = f"Menu {nama} berhasil dihapus!"
                    reset_form()
                    perbarui_daftar()
                else:
                    pesan.value = "Menu gagal dihapus!"

            except Exception:
                pesan.value = (
                    "Menu tidak bisa dihapus karena sudah "
                    "digunakan dalam pesanan."
                )

            page.update()

        dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text("Konfirmasi Hapus Menu"),
            content=ft.Text(
                f"Apakah kamu yakin ingin menghapus {nama}?"
            ),
            actions=[
                ft.TextButton(
                    "Batal",
                    on_click=batal
                ),
                ft.TextButton(
                    "Ya, Hapus",
                    on_click=konfirmasi_hapus
                )
            ],
            actions_alignment=ft.MainAxisAlignment.END
        )

        page.show_dialog(dialog)

    perbarui_daftar()

    return ft.View(
        route="/kelola-menu",

        appbar=ft.AppBar(
            title=ft.Text("Kelola Menu")
        ),

        controls=[
            ft.Column(
                controls=[

                    ft.Text(
                        "KELOLA MENU",
                        size=25,
                        weight=ft.FontWeight.BOLD
                    ),

                    ft.Divider(),

                    ft.Text(
                        "Form Menu",
                        size=20,
                        weight=ft.FontWeight.BOLD
                    ),

                    id_menu,
                    nama_menu,
                    harga,
                    deskripsi,
                    kategori,

                    ft.Button(
                        "Tambah Menu",
                        on_click=tambah
                    ),

                    ft.Button(
                        "Ubah Menu",
                        on_click=ubah
                    ),

                    ft.Button(
                        "Hapus Menu",
                        on_click=hapus
                    ),

                    ft.Button(
                        "Reset Form",
                        on_click=reset_form
                    ),

                    pesan,

                    ft.Divider(),

                    ft.Text(
                        "DAFTAR MENU",
                        size=20,
                        weight=ft.FontWeight.BOLD
                    ),

                    ft.Button(
                        "Refresh Daftar",
                        on_click=lambda e: perbarui_daftar()
                    ),

                    daftar_menu,

                    ft.Button(
                        "Kembali ke Beranda",
                        on_click=lambda e: page.navigate("/penjual")
                    )

                ],
                spacing=12,
                scroll=ft.ScrollMode.AUTO,
                expand=True
            )
        ]
    )