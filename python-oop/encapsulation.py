# encapsulation
# encapsulation adalah prinsip OOP yang menggabungkan data dan methods dalam satu unit (class) dan mengontrol akses ke data tersebut
# data penting disimpan di dalam dan hanya bisa diakses melalui cara yang terkontrol
# encapsulation penting karena
# Data protection - mencegah data diubah sembarangan
# Data Validation - memastikan data selalu dalam kondisi valid
# Interface Control - menentukan bagaimana data boleh diakses
# Maintenance - mudah mengubah internal implementation
# Security - menyembunyikan detail sensitive

class BankAccount:
    __no = ""
    __balance = 0

    def __init__(self, no):
        self.__no = no

    @property
    def balance(self):
        return self.__balance

    @property
    def no(self):
        return self.__no


    def topup(self, topup_amount):
        self.__balance += topup_amount

    def cashout(self, cashout_amount):
        if cashout_amount > self.__balance:
            raise ValueError("saldo tidak mencukupi")
        self.__balance -= cashout_amount

account2 = BankAccount("santi")
print(account2.no)
print(account2.balance)

account2.topup(10)
print(account2.balance)

account2.cashout(2)
print(account2.balance)

