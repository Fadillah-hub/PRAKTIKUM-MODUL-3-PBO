
# A. Membuat class Laptop
class Laptop:
    def nyalakan(self):
        return "Laptop berhasil dinyalakan"


# Membuat class Smartphone
class Smartphone:
    def nyalakan(self):
        return "Smartphone berhasil dinyalakan"


# B. Membuat fungsi tes_nyala()
def tes_nyala(obj):
    print(obj.nyalakan())


# C. Demonstrasi Duck Typing
l = Laptop()
s = Smartphone()

tes_nyala(l)
tes_nyala(s)
