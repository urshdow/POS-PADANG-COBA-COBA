import flet as ft
from services.menu_service import MenuService


def tampilkan_beranda_user(page, pengguna, keranjang, logout):

    menu_service = MenuService()

    daftar_menu = menu_service.ambil_semua_menu()

    # Menampilkan daftar menu
    daftar_kontrol = []
    label_keranjang = ft.Text(
        f"Lihat keranjang · {sum(keranjang.values())} item"
    )

    for data in daftar_menu:

        menu_id = data[0]
        nama_menu = data[1]
        harga = data[2]
        deskripsi = data[3]
        kategori = data[4]

        def tambah_menu(e, id_menu=menu_id):

            keranjang[id_menu] = keranjang.get(id_menu, 0) + 1
            label_keranjang.value = f"Lihat keranjang · {sum(keranjang.values())} item"

            page.update()

        kartu_menu = ft.Card(
            elevation=2,
            bgcolor="#FFFFFF",
            content=ft.Container(
                border_radius=16,
                content=ft.Column(
                    controls=[
                        ft.Text(
                            nama_menu,
                            size=19,
                            color="#292321",
                            weight=ft.FontWeight.BOLD
                        ),

                        ft.Text(f"{kategori or 'Menu'} · {deskripsi or 'Hidangan khas rumah makan Padang'}",
                                color="#766D68"),

                        ft.Text(
                            f"Rp{harga:,}".replace(",", "."),
                            size=18, color="#8B2525",
                            weight=ft.FontWeight.BOLD
                        ),

                        ft.Button(
                            "Tambah ke keranjang",
                            icon=ft.Icons.ADD_SHOPPING_CART,
                            on_click=tambah_menu,
                            style=ft.ButtonStyle(
                                bgcolor="#8B2525", color="#FFFFFF",
                                shape=ft.RoundedRectangleBorder(radius=11), padding=12)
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
                    ft.Container(
                        padding=22, border_radius=20, bgcolor="#8B2525",
                        content=ft.Column([
                            ft.Text("MASAKAN PADANG", size=12, color="#F6D8C8",
                                    weight=ft.FontWeight.BOLD),
                            ft.Text(f"Selamat datang, {pengguna.nama}", size=24,
                                    color="#FFFFFF", weight=ft.FontWeight.BOLD),
                            ft.Text("Pilih hidangan favoritmu hari ini.", color="#F8E9E4")
                        ], spacing=8)
                    ),

                    ft.Row([
                        ft.Text("Menu pilihan", size=20, weight=ft.FontWeight.BOLD,
                                color="#292321"),
                        ft.Container(expand=True),
                        ft.Icon(ft.Icons.RESTAURANT_MENU, color="#8B2525")
                    ]),

                    *daftar_kontrol,

                    ft.Button(
                        content=label_keranjang,
                        icon=ft.Icons.SHOPPING_BAG_OUTLINED,
                        on_click=lambda e: page.navigate("/keranjang"),
                        style=ft.ButtonStyle(
                            bgcolor="#8B2525", color="#FFFFFF",
                            shape=ft.RoundedRectangleBorder(radius=12), padding=14)
                    ),

                    ft.Button(
                        "Riwayat Pesanan",
                        icon=ft.Icons.HISTORY,
                        on_click=lambda e: page.navigate("/status-pesanan"),
                        style=ft.ButtonStyle(
                            bgcolor="#FFFFFF", color="#292321",
                            shape=ft.RoundedRectangleBorder(radius=12), padding=14)
                    ),

                    ft.TextButton("Keluar dari akun", on_click=logout,
                                style=ft.ButtonStyle(bgcolor="#8B2525"))
                ],
                spacing=15,
                scroll=ft.ScrollMode.AUTO,
                expand=True
            )
        ]
    )
