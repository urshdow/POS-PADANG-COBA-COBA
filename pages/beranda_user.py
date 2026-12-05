import flet as ft
from services.menu_service import MenuService


def tampilkan_beranda_user(page, pengguna, keranjang, logout):

    menu_service = MenuService()

    daftar_menu = menu_service.ambil_semua_menu()

    # Informasi jumlah keranjang
    jumlah_keranjang = ft.Text(
        f"Jumlah item di keranjang: {sum(keranjang.values())}",
        size=16
    )

    # Menampilkan daftar menu
    daftar_kontrol = []

    for data in daftar_menu:

        menu_id = data[0]
        nama_menu = data[1]
        harga = data[2]
        deskripsi = data[3]
        kategori = data[4]

        def tambah_menu(e, id_menu=menu_id):

            keranjang[id_menu] = keranjang.get(id_menu, 0) + 1

            jumlah_keranjang.value = (
                f"Jumlah item di keranjang: "
                f"{sum(keranjang.values())}"
            )

            page.update()

        kartu_menu = ft.Card(
            content=ft.Container(
                content=ft.Column(
                    controls=[
                        ft.Text(
                            nama_menu,
                            size=20,
                            weight=ft.FontWeight.BOLD
                        ),

                        ft.Text(f"Kategori: {kategori}"),

                        ft.Text(deskripsi or "Tidak ada deskripsi"),

                        ft.Text(
                            f"Harga: Rp{harga:,}".replace(",", "."),
                            size=16
                        ),

                        ft.Button(
                            "Tambah ke Keranjang",
                            on_click=tambah_menu
                        )
                    ],
                    spacing=8
                ),
                padding=15
            )
        )

        daftar_kontrol.append(kartu_menu)

    if not daftar_menu:
        daftar_kontrol.append(
            ft.Text("Belum ada menu yang tersedia.")
        )

    return ft.View(
        route="/pembeli",

        appbar=ft.AppBar(
            title=ft.Text("POS PADANG")
        ),

        controls=[
            ft.Column(
                controls=[
                    ft.Text(
                        f"Selamat datang, {pengguna.nama}!",
                        size=25,
                        weight=ft.FontWeight.BOLD
                    ),

                    ft.Text("Silakan pilih makanan favoritmu."),

                    ft.Divider(),

                    ft.Text(
                        "DAFTAR MENU",
                        size=22,
                        weight=ft.FontWeight.BOLD
                    ),

                    *daftar_kontrol,

                    ft.Divider(),

                    jumlah_keranjang,

                    ft.Button(
                        "Lihat Keranjang",
                        on_click=lambda e: page.navigate("/keranjang")
                    ),

                    ft.Button(
                        "Riwayat Pesanan",
                        on_click=lambda e: page.navigate("/status-pesanan")
                    ),

                    ft.Button(
                        "Logout",
                        on_click=logout
                    )
                ],
                spacing=15,
                scroll=ft.ScrollMode.AUTO,
                expand=True
            )
        ]
    )