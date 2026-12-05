from services.auth_service import AuthService
from services.payment_service import PaymentService

auth = AuthService()
pengguna = auth.login("budi123", "latihan123")

payment_service = PaymentService()
laporan = payment_service.ambil_laporan_pembayaran(pengguna)

print("=== LAPORAN PEMBAYARAN ===")
for data in laporan:
    print(data)