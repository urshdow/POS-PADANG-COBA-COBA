import flet as ft
from services.payment_service import PaymentService


def tampilkan_laporan_penjualan(page, pengguna):

    payment_service = PaymentService()

    laporan = payment_service.ambil_laporan_pembayaran(pengguna)

    # Menghitung berdasarkan total tagihan
    total_pendapatan = sum(data[7] for data in laporan)

    jumlah_transaksi = len(laporan)

    total_tunai = sum(
        data[7] for data in laporan
        if data[3] == "tunai"
    )

    total_qris = sum(
        data[7] for data in laporan
        if data[3] == "qris"
    )

    daftar_transaksi = ft.Column(spacing=10)

    def rupiah(angka):
        return f"Rp{angka:,}".replace(",", ".")

    if not laporan:
        daftar_transaksi.controls.append(
            ft.Text("Belum ada transaksi pembayaran.")
        )

    else:
        for data in laporan:

            (
                id_pembayaran,
                id_pesanan,
                nama_pembeli,
                metode,
                jumlah_bayar,
                status,
                tanggal,
                total_tagihan
            ) = data

            kembalian = jumlah_bayar - total_tagihan

            daftar_transaksi.controls.append(
                ft.Card(
                    content=ft.Container(
                        padding=15,
                        content=ft.Column(
                            controls=[
                                ft.Text(
                                    f"Pembayaran #{id_pembayaran}",
                                    weight=ft.FontWeight.BOLD
                                ),

                                ft.Text(f"Pesanan: #{id_pesanan}"),
                                ft.Text(f"Pembeli: {nama_pembeli}"),
                                ft.Text(f"Metode: {metode.upper()}"),

                                ft.Text(
                                    f"Total Tagihan: {rupiah(total_tagihan)}"
                                ),

                                ft.Text(
                                    f"Uang Diterima: {rupiah(jumlah_bayar)}"
                                ),

                                ft.Text(
                                    f"Kembalian: {rupiah(kembalian)}"
                                ),

                                ft.Text(f"Status: {status}"),
                                ft.Text(f"Tanggal: {tanggal}")
                            ],
                            spacing=8
                        )
                    )
                )
            )

    return ft.View(
        route="/laporan-penjualan",

        appbar=ft.AppBar(
            title=ft.Text("Laporan Penjualan")
        ),

        controls=[
            ft.Column(
                controls=[
                    ft.Text(
                        "Ringkasan Penjualan",
                        size=24,
                        weight=ft.FontWeight.BOLD
                    ),

                    ft.Text(
                        f"Total Pendapatan: {rupiah(total_pendapatan)}"
                    ),

                    ft.Text(
                        f"Jumlah Transaksi: {jumlah_transaksi}"
                    ),

                    ft.Text(
                        f"Pembayaran Tunai: {rupiah(total_tunai)}"
                    ),

                    ft.Text(
                        f"Pembayaran QRIS: {rupiah(total_qris)}"
                    ),

                    ft.Divider(),

                    ft.Text(
                        "Riwayat Transaksi",
                        size=20,
                        weight=ft.FontWeight.BOLD
                    ),

                    daftar_transaksi,

                    ft.Button(
                        "Kembali",
                        on_click=lambda e: page.navigate("/penjual")
                    )
                ],
                spacing=15,
                scroll=ft.ScrollMode.AUTO,
                expand=True
            )
        ]
    )