import flet as ft

from services.order_service import OrderService
from services.payment_service import PaymentService


def tampilkan_pembayaran(page, pengguna):

    order_service = OrderService()
    payment_service = PaymentService()

    daftar_pesanan = order_service.ambil_semua_pesanan(pengguna)

    pesanan_selesai = [
        p for p in daftar_pesanan
        if p[5] == "selesai"
    ]

    pilihan_pesanan = ft.Dropdown(
        label="Pilih Pesanan",
        options=[
            ft.DropdownOption(
                key=str(p[0]),
                text=f"Pesanan #{p[0]} - Meja {p[2]} - Rp{p[4]:,}".replace(",", ".")
            )
            for p in pesanan_selesai
        ]
    )

    metode_pembayaran = ft.Dropdown(
        label="Metode Pembayaran",
        options=[
            ft.DropdownOption(key="tunai", text="Tunai")
        ]
    )
    jumlah_bayar = ft.TextField(
        label="Jumlah Uang Dibayarkan",
        keyboard_type=ft.KeyboardType.NUMBER
    )

    pesan = ft.Text()
    rincian = ft.Column(spacing=8)

    tombol_proses = ft.Button(
        "Proses Pembayaran"
    )

    def rupiah(angka):
        return f"Rp{angka:,}".replace(",", ".")

    def proses_pembayaran(e):

        if not pilihan_pesanan.value:
            pesan.value = "Pilih pesanan terlebih dahulu."
            page.update()
            return

        if not metode_pembayaran.value:
            pesan.value = "Pilih metode pembayaran."
            page.update()
            return

        try:
            uang = int(jumlah_bayar.value)
        except (ValueError, TypeError):
            pesan.value = "Masukkan nominal yang valid."
            page.update()
            return

        tombol_proses.disabled = True
        pesan.value = "Memproses pembayaran..."
        page.update()

        try:
            hasil = payment_service.proses_pembayaran(
                pengguna,
                int(pilihan_pesanan.value),
                metode_pembayaran.value,
                uang
            )

            if hasil:

                pesan.value = "Pembayaran berhasil!"

                rincian.controls = [
                    ft.Text(
                        f"Total Tagihan: {rupiah(hasil['total_tagihan'])}"
                    ),
                    ft.Text(
                        f"Uang Diterima: {rupiah(hasil['jumlah_bayar'])}"
                    ),
                    ft.Text(
                        f"Kembalian: {rupiah(hasil['kembalian'])}",
                        size=20,
                        weight=ft.FontWeight.BOLD
                    )
                ]

            else:
                pesan.value = "Pembayaran gagal."
                tombol_proses.disabled = False

        except Exception as error:
            pesan.value = f"Terjadi kesalahan: {error}"
            tombol_proses.disabled = False

        page.update()

    tombol_proses.on_click = proses_pembayaran

    return ft.View(
        route="/pembayaran",

        appbar=ft.AppBar(
            title=ft.Text("Pembayaran")
        ),

        controls=[
            ft.Column(
                controls=[
                    ft.Text(
                        "Form Pembayaran",
                        size=24
                    ),

                    pilihan_pesanan,
                    metode_pembayaran,
                    jumlah_bayar,

                    tombol_proses,
                    pesan,
                    rincian,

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