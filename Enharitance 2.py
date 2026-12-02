
# A. Membuat class Person
class Person:
    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    def info(self):
        return f"Nama: {self.nama}, Umur: {self.umur} tahun"


# B. Membuat class Mahasiswa yang mewarisi Person
class Mahasiswa(Person):
    def __init__(self, nama, umur, nim):
        # C. Menggunakan super() untuk inisialisasi parent class
        super().__init__(nama, umur)
        self.nim = nim

    def info(self):
        return f"Nama: {self.nama}, Umur: {self.umur} tahun, NIM: {self.nim}"


# D. Instansiasi objek dan memanggil method info()
p = Person("Andi", 20)
m = Mahasiswa("Budi", 21, "231001")

print(p.info())
print(m.info())
