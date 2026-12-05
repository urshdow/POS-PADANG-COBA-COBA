
import flet as ft
from services.user_service import UserService


def tampilkan_register(page):

    user_service = UserService()

    nama = ft.TextField(
        label="Nama Lengkap",
        width=300
    )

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

    konfirmasi_password = ft.TextField(
        label="Konfirmasi Password",
        password=True,
        can_reveal_password=True,
        width=300
    )

    pesan = ft.Text()

    def proses_register(e):

        nama_user = nama.value.strip()
        username_user = username.value.strip()
        password_user = password.value
        konfirmasi = konfirmasi_password.value

        if not nama_user or not username_user or not password_user:
            pesan.value = "Semua kolom wajib diisi!"
            page.update()
            return

        if len(username_user) < 3:
            pesan.value = "Username minimal 3 karakter!"
            page.update()
            return

        if len(password_user) < 6:
            pesan.value = "Password minimal 6 karakter!"
            page.update()
            return

        if password_user != konfirmasi:
            pesan.value = "Konfirmasi password tidak cocok!"
            page.update()
            return

        try:
            user_service.tambah_user(
                nama_user,
                username_user,
                password_user,
                "pembeli"
            )

            pesan.value = (
                "Pendaftaran berhasil! "
                "Silakan login menggunakan akun baru."
            )

            nama.value = ""
            username.value = ""
            password.value = ""
            konfirmasi_password.value = ""

            tombol_daftar.disabled = True

        except ValueError as error:
            if str(error) == "Username sudah digunakan!":
                pesan.value = str(error)
            else:
                pesan.value = f"Pendaftaran gagal: {error}"

        except Exception as error:
            pesan.value = f"Pendaftaran gagal: {error}"

        page.update()

    tombol_daftar = ft.Button(
        "DAFTAR",
        width=300,
        on_click=proses_register
    )

    return ft.View(
        route="/register",

        appbar=ft.AppBar(
            title=ft.Text("Registrasi POS Padang")
        ),

        controls=[
            ft.Column(
                controls=[
                    ft.Text(
                        "BUAT AKUN BARU",
                        size=28,
                        weight=ft.FontWeight.BOLD
                    ),

                    ft.Text("Silakan isi data diri Anda."),

                    nama,
                    username,
                    password,
                    konfirmasi_password,

                    tombol_daftar,

                    pesan,

                    ft.Button(
                        "Kembali ke Login",
                        width=300,
                        on_click=lambda e: page.navigate("/login")
                    )
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=15,
                expand=True
            )
        ]
    )
