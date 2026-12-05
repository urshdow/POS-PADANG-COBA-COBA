
import flet as ft

from services.menu_service import MenuService
from services.order_service import OrderService


def tampilkan_keranjang(page, pengguna, keranjang):

    menu_service = MenuService()
    order_service = OrderService()

    daftar_menu = menu_service.ambil_semua_menu()
    daftar_meja = order_service.ambil_meja_tersedia()

    # Menyimpan data menu berdasarkan ID
    menu_dict = {
        data[0]: data for data in daftar_menu
    }

    daftar_item = ft.Column(spacing=10)

    total_teks = ft.Text(
        size=20,
        weight=ft.FontWeight.BOLD
    )

    pesan = ft.Text()

    # Pilihan meja
    pilihan_meja = ft.Dropdown(
        label="Pilih Nomor Meja",
        width=300,
        options=[
            ft.DropdownOption(
                key=str(meja[0]),
                text=f"Meja {meja[1]}"
            )
            for meja in daftar_meja
        ]
    )

    def rupiah(angka):
        return f"Rp{angka:,.0f}".replace(",", ".")

    # Memperbarui tampilan keranjang
    def perbarui_keranjang():

        daftar_item.controls.clear()

        total = 0

        for menu_id, jumlah in list(keranjang.items()):

            data = menu_dict.get(menu_id)

            if data is None:
                continue

            nama = data[1]
            harga = data[2]
            subtotal = harga * jumlah

            total += subtotal

            def tambah(e, id_menu=menu_id):
                keranjang[id_menu] += 1
                perbarui_keranjang()

            def kurangi(e, id_menu=menu_id):

                keranjang[id_menu] -= 1

                if keranjang[id_menu] <= 0:
                    del keranjang[id_menu]

                perbarui_keranjang()

            daftar_item.controls.append(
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

                                ft.Text(
                                    f"Harga: {rupiah(harga)}"
                                ),

                                ft.Text(
                                    f"Subtotal: {rupiah(subtotal)}"
                                ),

                                ft.Row(
                                    controls=[
                                        ft.Button(
                                            "-",
                                            on_click=kurangi
                                        ),

                                        ft.Text(str(jumlah)),

                                        ft.Button(
                                            "+",
                                            on_click=tambah
                                        )
                                    ]
                                )
                            ]
                        )
                    )
                )
            )

        if not daftar_item.controls:
            daftar_item.controls.append(
                ft.Text("Keranjang masih kosong.")
            )

        total_teks.value = f"Total: {rupiah(total)}"

        page.update()

    # Status checkout
    sedang_checkout = False

    # Memproses checkout
    def checkout(e):

        nonlocal sedang_checkout

        # Mencegah klik berulang
        if sedang_checkout:
            return

        if not keranjang:
            pesan.value = "Keranjang masih kosong!"
            page.update()
            return

        if not pilihan_meja.value:
            pesan.value = "Silakan pilih nomor meja!"
            page.update()
            return

        # Mengunci tombol checkout
        sedang_checkout = True
        tombol_checkout.disabled = True

        pesan.value = "Sedang memproses pesanan..."
        page.update()

        try:
            order_id = order_service.buat_pesanan(
                pengguna,
                int(pilihan_meja.value),
                dict(keranjang)
            )

            if order_id is not None:

                keranjang.clear()

                pesan.value = (
                    f"Pesanan berhasil dibuat! "
                    f"ID Pesanan: {order_id}"
                )

                perbarui_keranjang()

            else:
                sedang_checkout = False
                tombol_checkout.disabled = False
                pesan.value = "Pesanan gagal dibuat!"

        except Exception as error:

            sedang_checkout = False
            tombol_checkout.disabled = False

            pesan.value = f"Terjadi kesalahan: {error}"

        page.update()

    # Membuat tombol checkout
    tombol_checkout = ft.Button(
        "CHECKOUT",
        on_click=checkout
    )

    perbarui_keranjang()

    return ft.View(
        route="/keranjang",

        appbar=ft.AppBar(
            title=ft.Text("Keranjang Belanja")
        ),

        controls=[
            ft.Column(
                controls=[
                    ft.Text(
                        "KERANJANG SAYA",
                        size=25,
                        weight=ft.FontWeight.BOLD
                    ),

                    daftar_item,

                    ft.Divider(),

                    total_teks,

                    pilihan_meja,

                    tombol_checkout,

                    ft.Button(
                        "Kembali ke Menu",
                        on_click=lambda e: page.navigate("/pembeli")
                    ),

                    pesan
                ],
                spacing=15,
                scroll=ft.ScrollMode.AUTO,
                expand=True
            )
        ]
    )
