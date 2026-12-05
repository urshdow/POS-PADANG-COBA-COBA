import flet as ft
from services.order_service import OrderService


def tampilkan_pesanan_masuk(page, pengguna):
    order_service = OrderService()

    daftar_pesanan = ft.Column(spacing=15)
    pesan = ft.Text()

    def perbarui_pesanan():
        daftar_pesanan.controls.clear()

        pesanan = order_service.ambil_semua_pesanan(pengguna)

        if not pesanan:
            daftar_pesanan.controls.append(
                ft.Text("Belum ada pesanan masuk.")
            )
        else:
            for data in pesanan:
                (
                    id_pesanan,
                    nama_pembeli,
                    nomor_meja,
                    tanggal,
                    total,
                    status
                ) = data

                detail = order_service.ambil_detail_pesanan(
                    pengguna, id_pesanan
                )

                daftar_detail = []

                for nama_menu, jumlah, subtotal in detail:
                    daftar_detail.append(
                        ft.Text(
                            f"{nama_menu} x {jumlah} "
                            f"= Rp{subtotal:,}".replace(",", ".")
                        )
                    )

                tombol = None

                if status == "menunggu":
                    tombol = ft.Button(
                        "Proses Pesanan",
                        on_click=lambda e, id=id_pesanan: ubah_status(
                            id, "diproses"
                        )
                    )

                elif status == "diproses":
                    tombol = ft.Button(
                        "Selesaikan Pesanan",
                        on_click=lambda e, id=id_pesanan: ubah_status(
                            id, "selesai"
                        )
                    )

                isi_kartu = [
                    ft.Text(
                        f"Pesanan #{id_pesanan}",
                        size=18,
                        weight=ft.FontWeight.BOLD
                    ),
                    ft.Text(f"Pembeli: {nama_pembeli}"),
                    ft.Text(f"Meja: {nomor_meja}"),
                    ft.Text(f"Tanggal: {tanggal}"),
                    ft.Divider(),
                    ft.Text(
                        "Detail Pesanan:",
                        weight=ft.FontWeight.BOLD
                    ),
                    *daftar_detail,
                    ft.Divider(),
                    ft.Text(
                        f"Total: Rp{total:,}".replace(",", "."),
                        weight=ft.FontWeight.BOLD
                    ),
                    ft.Text(f"Status: {status}")
                ]

                if tombol is not None:
                    isi_kartu.append(tombol)

                daftar_pesanan.controls.append(
                    ft.Card(
                        content=ft.Container(
                            padding=15,
                            content=ft.Column(isi_kartu)
                        )
                    )
                )

        page.update()

    def ubah_status(id_pesanan, status_baru):
        berhasil = order_service.ubah_status_pesanan(
            pengguna,
            id_pesanan,
            status_baru
        )

        if berhasil:
            pesan.value = "Status pesanan berhasil diperbarui."
        else:
            pesan.value = "Status pesanan gagal diperbarui."

        perbarui_pesanan()

    perbarui_pesanan()

    return ft.View(
        route="/pesanan-masuk",
        appbar=ft.AppBar(
            title=ft.Text("Pesanan Masuk")
        ),
        controls=[
            ft.Column(
                controls=[
                    ft.Text("Daftar Pesanan", size=24),
                    ft.Button(
                        "Refresh",
                        on_click=lambda e: perbarui_pesanan()
                    ),
                    pesan,
                    daftar_pesanan,
                    ft.Button(
                        "Kembali ke Beranda",
                        on_click=lambda e: page.navigate("/penjual")
                    )
                ],
                scroll=ft.ScrollMode.AUTO,
                expand=True
            )
        ]
    )