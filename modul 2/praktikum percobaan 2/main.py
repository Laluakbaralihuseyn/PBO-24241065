class RekeningBank:
    def __init__(self, nama, saldo):
        self.nama = nama
        self.saldo = saldo 


akun_budi = RekeningBank("Budi", 1000000)
print(f"Saldo awal Budi: {akun_budi.saldo}")

akun_budi.saldo = -5000000
print(f"Saldo akhir Budi: {akun_budi.saldo}")

print(f"nama pemilik:{akun_budi.nama}")
try:
    print(f"saldo akhir budi:{akun_budi.saldo}")
except AttributeError as e:
    print(f"error: {e}")