# Inheritance adalah kemampuan untuk membuat class baru berdasarkan class yang sudah ada
# class baru (child/subclass) mewarisi properties dan methods dari class lama (parent/superclasss)
# dan bisa menambahkan atau mengubah functionality

# keuntungan inheritance
# Code reuse - tidak menulis ulang kode yang sama
# Consistency - interface/blueprint yang sama antar class yang berelasi
# Maintainability - mudah menambah tipe baru tanpa ubah terlalu banyak kode
# Polymorphism - memperlakukan object yang berbeda dengan interface/blueprint yang sama

# function super() - Akses parent class
# super() digunakan untuk mengakses methods dan attributes dari parent class.
# super() biasanya sering digunakan untuk memanggil constructor(__init__) di parent class

# Method Overriding adalah mendefinikan ulang method parent di child class dengan implementasi berbeda
# saat melakukan method overriding, jika ingin memanggil method parent class yang sama bisa memanfaatkan super().

# multilevel inheritance
# class bisa inherit dari class yang juga sudah inherit (inheritance chain)
# tidak ada batasan untuk inheritance
# tidak disarankan terlalu banyak level pewarisan


# Multiple Inheritance
# melakukan pewarisan lebih dari satu
# multiple inheritance bisa menyebabkan diamond problem


class Kendaraan:
    def __init__(self, merek, tahun):
        self.merek = merek
        self.tahun = tahun

    def info(self):
        return f"Merek: {self.merek}, Tahun: {self.tahun}"

    def nyalakan(self):
        print(f"{self.merek} dinyalakan")

# class Child Mobil
class Mobil(Kendaraan):

    def __init__(self, merek, tahun, jumlah_roda):
        super().__init__(merek, tahun)
        self.jumlah_roda = jumlah_roda

    def klakson(self):
        print(f"Mobil {self.info()} memiliki klakson")

class Motor(Kendaraan):
    def klakson(self):
        print(f"Motor {self.info()} memiliki klakson")

    def nyalakan(self):
        print(f"{self.merek} dinyalakan secara otomatis")

avanza = Mobil("Avanza", 2019, 4)
avanza.nyalakan()
avanza.klakson()
print(avanza.jumlah_roda)

scoopy = Motor("Scoopy", 2022)
scoopy.nyalakan()
scoopy.klakson()

# multilevel inheritance

class Karyawan:
    def __init__(self, nama, gaji):
        self.nama = nama
        self.gaji = gaji

class KaryawanTetap(Karyawan):
    pass

class Manager(KaryawanTetap):
    pass

class VicePresident(Manager):
    pass

# Multiple Inheritance

class BisaBerlari:
    def berlari(self):
        print("Berlari sangat cepat")

class BisaBerenang:
    def berenang(self):
        print("Berenang sangat cepat")

class Atlit(BisaBerlari, BisaBerenang):
    def __init__(self, name):
        self.name = name

maya = Atlit("Maya")
maya.berlari()
maya.berenang()

# diamond problem
class A:
    def method(self):
        print("Method from A")

class B(A):
    def method(self):
        print("Method from B")

class C(A):
    def method(self):
        print("Method from C")

class D(B, C):
    pass

d = D()
d.method()


# type checking
veronica = Karyawan("veronicq", 1000)
santi = KaryawanTetap("santi", 2000)
alex = Manager("alex", 3000)
samantha = VicePresident("samantha", 4000)

print(isinstance(veronica, Karyawan))
print(isinstance(santi, Karyawan))
print(isinstance(alex, Karyawan))
print(isinstance(samantha, Karyawan))

# Best Practice untuk Inheritance
# selalu panggil super().__init__() dalam child constructor
# Hanya override methods yang butuh behavior berbeda
# gunakan isinstance() untuk type checking
# level inheritance tidak terlalu dalam (max 3 - 4 levels)
# jangan override tanpa alasan yang jelas
# jangan buat inheritance hierarchy yang terlalu kompleks
# jangan multiple inheritance kecuali bener bener diperlukan

