import flet as ft


def tampilkan_beranda_penjual(page, pengguna, logout):

    return ft.View(
        route="/penjual",

        appbar=ft.AppBar(
            title=ft.Text("Dashboard Penjual")
        ),

        controls=[
            ft.Column(
                controls=[

                    ft.Text(
                        f"Selamat datang, {pengguna.nama}!",
                        size=24,
                        weight=ft.FontWeight.BOLD
                    ),

                    ft.Text(
                        "Silakan pilih fitur yang ingin dikelola."
                    ),

                    ft.Divider(),

                    ft.Button(
                        "Pesanan Masuk",
                        on_click=lambda e: page.navigate(
                            "/pesanan-masuk"
                        )
                    ),

                    ft.Button(
                        "Kelola Menu",
                        on_click=lambda e: page.navigate(
                            "/kelola-menu"
                        )
                    ),

                    ft.Button(
                        "Pembayaran",
                        on_click=lambda e: page.navigate(
                            "/pembayaran"
                        )
                    ),

                    ft.Button(
                        "Laporan Penjualan",
                        on_click=lambda e: page.navigate(
                            "/laporan-penjualan"
                        )
                    ),

                    ft.Divider(),

                    ft.Button(
                        "Logout",
                        on_click=logout
                    )

                ],
                spacing=15
            )
        ]
    )