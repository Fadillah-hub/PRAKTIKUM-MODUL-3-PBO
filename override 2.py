# A. Membuat class Bentuk
class Bentuk:
    def luas(self):
        return 0


# B. Membuat class Persegi
class Persegi(Bentuk):
    def __init__(self, sisi):
        self.sisi = sisi

    def luas(self):
        return self.sisi * self.sisi


# Membuat class Lingkaran
class Lingkaran(Bentuk):
    def __init__(self, jari_jari):
        self.jari_jari = jari_jari

    def luas(self):
        return 3.14 * self.jari_jari * self.jari_jari


# C. Membuat objek dan memanggil method luas()
b = Bentuk()
p = Persegi(5)
l = Lingkaran(7)

print("Luas Bentuk:", b.luas())
print("Luas Persegi:", p.luas())
print("Luas Lingkaran:", l.luas())
