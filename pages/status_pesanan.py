import flet as ft
from services.order_service import OrderService


def tampilkan_status_pesanan(page, pengguna):

    order_service = OrderService()

    daftar_pesanan = ft.Column(spacing=15)

    def rupiah(angka):
        return f"Rp{angka:,.0f}".replace(",", ".")

    def perbarui_pesanan():

        daftar_pesanan.controls.clear()

        data_pesanan = order_service.ambil_pesanan_pembeli(
            pengguna
        )

        if not data_pesanan:
            daftar_pesanan.controls.append(
                ft.Text("Belum ada riwayat pesanan.")
            )

        for data in data_pesanan:

            order_id = data[0]
            nomor_meja = data[1]
            tanggal = data[2]
            total = data[3]
            status = data[4]

            kartu = ft.Card(
                content=ft.Container(
                    padding=15,
                    content=ft.Column(
                        controls=[
                            ft.Text(
                                f"Pesanan #{order_id}",
                                size=20,
                                weight=ft.FontWeight.BOLD
                            ),

                            ft.Text(f"Nomor Meja: {nomor_meja}"),

                            ft.Text(f"Tanggal: {tanggal}"),

                            ft.Text(f"Total: {rupiah(total)}"),

                            ft.Text(
                                f"Status: {status.upper()}",
                                weight=ft.FontWeight.BOLD
                            )
                        ],
                        spacing=8
                    )
                )
            )

            daftar_pesanan.controls.append(kartu)

    perbarui_pesanan()

    return ft.View(
        route="/status-pesanan",

        appbar=ft.AppBar(
            title=ft.Text("Riwayat Pesanan")
        ),

        controls=[
            ft.Column(
                controls=[
                    ft.Text(
                        "RIWAYAT PESANAN SAYA",
                        size=23,
                        weight=ft.FontWeight.BOLD
                    ),

                    daftar_pesanan,

                    ft.Button(
                        "Perbarui Status",
                        on_click=lambda e: perbarui_pesanan()
                    ),

                    ft.Button(
                        "Kembali ke Menu",
                        on_click=lambda e: page.navigate("/pembeli")
                    )
                ],
                spacing=15,
                scroll=ft.ScrollMode.AUTO,
                expand=True
            )
        ]
    )