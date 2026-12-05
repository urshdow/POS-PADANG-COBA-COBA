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
                    ft.Container(
                        padding=22, border_radius=20, bgcolor="#8B2525",
                        content=ft.Column([
                            ft.Text("DASHBOARD PENJUAL", size=12, color="#F6D8C8",
                                    weight=ft.FontWeight.BOLD),
                            ft.Text(f"Halo, {pengguna.nama}", size=26,
                                    color="#FFFFFF", weight=ft.FontWeight.BOLD),
                            ft.Text("Kelola operasional rumah makan Anda.", color="#F8E9E4")
                        ], spacing=8)
                    ),
                    ft.Text("MENU UTAMA", size=13, color="#766D68",
                            weight=ft.FontWeight.BOLD),
                    ft.Button("Pesanan Masuk", icon=ft.Icons.RECEIPT_LONG,
                              on_click=lambda e: page.navigate("/pesanan-masuk"),
                              style=ft.ButtonStyle(
                                  bgcolor="#FFFFFF", color="#292321",
                                  shape=ft.RoundedRectangleBorder(radius=14), padding=18)),
                    ft.Button("Kelola Menu", icon=ft.Icons.RESTAURANT_MENU,
                              on_click=lambda e: page.navigate("/kelola-menu"),
                              style=ft.ButtonStyle(
                                  bgcolor="#FFFFFF", color="#292321",
                                  shape=ft.RoundedRectangleBorder(radius=14), padding=18)),
                    ft.Button("Pembayaran", icon=ft.Icons.PAYMENTS_OUTLINED,
                              on_click=lambda e: page.navigate("/pembayaran"),
                              style=ft.ButtonStyle(
                                  bgcolor="#FFFFFF", color="#292321",
                                  shape=ft.RoundedRectangleBorder(radius=14), padding=18)),
                    ft.Button("Laporan Penjualan", icon=ft.Icons.BAR_CHART,
                              on_click=lambda e: page.navigate("/laporan-penjualan"),
                              style=ft.ButtonStyle(
                                  bgcolor="#FFFFFF", color="#292321",
                                  shape=ft.RoundedRectangleBorder(radius=14), padding=18)),
                    ft.Container(height=8),
                    ft.TextButton("Keluar dari akun", on_click=logout,
                                  style=ft.ButtonStyle(color="#8B2525"))
                ],
                spacing=14,
                scroll=ft.ScrollMode.AUTO,
                expand=True
            )
        ]
    )
