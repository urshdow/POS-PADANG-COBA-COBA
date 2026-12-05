
import flet as ft
from services.auth_service import AuthService


def tampilkan_login(page, setelah_login, buka_register):

    auth = AuthService()

    username = ft.TextField(
        label="Username",
        width=300
    )

    password = ft.TextField(
        label="Password",
        password=True,
        can_reveal_password=True,
        width=300
    )

    pesan = ft.Text()

    def proses_login(e):

        nama_user = username.value.strip()
        kata_sandi = password.value

        if not nama_user or not kata_sandi:
            pesan.value = "Username dan password wajib diisi!"
            page.update()
            return

        pengguna = auth.login(
            nama_user,
            kata_sandi
        )

        if pengguna is None:
            pesan.value = "Username atau password salah!"
            page.update()
            return

        pesan.value = "Login berhasil!"

        setelah_login(pengguna)

    return ft.View(
        route="/login",

        appbar=ft.AppBar(
            title=ft.Text("POS Padang")
        ),

        controls=[
            ft.Column(
                controls=[
                    ft.Text(
                        "SELAMAT DATANG",
                        size=28,
                        weight=ft.FontWeight.BOLD
                    ),

                    ft.Text("Silakan login ke akun Anda"),

                    username,
                    password,

                    ft.Button(
                        "LOGIN",
                        width=300,
                        on_click=proses_login
                    ),

                    pesan,

                    ft.Divider(),

                    ft.Text("Belum memiliki akun?"),

                    ft.Button(
                        "DAFTAR AKUN BARU",
                        width=300,
                        on_click=lambda e: buka_register()
                    )
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                expand=True,
                spacing=20
            )
        ]
    )
