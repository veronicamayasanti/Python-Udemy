class Kampus:
    nama = ""
    alamat = ""

class Mahasiswa:
    nim = 0
    nama = ""

    def perkenalan(self):
        print(f"hello nama saya {self.nama}")

    def helo (self, nama):
        print(f"Halo {nama}, nama saya {self.nama}")

kampus1 = Kampus()
kampus2 = Kampus()

print(type(kampus1))
print(type(kampus2))

mahasiswa1 = Mahasiswa()
mahasiswa1.nim = 1234
mahasiswa1.nama = "maya"
mahasiswa1.perkenalan()
mahasiswa1.helo("dian")

print(mahasiswa1.nim)
print(mahasiswa1.nama)

mahasiswa2 = Mahasiswa()
mahasiswa2.nim = 56780
mahasiswa2.nama = "wijaya"
mahasiswa2.perkenalan()
mahasiswa2.helo("dina")
print(mahasiswa2.nim)

print(mahasiswa2.nim)
print(mahasiswa2.nama)


print(type(mahasiswa1))
print(type(mahasiswa2))