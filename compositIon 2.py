
# A. Membuat class Penulis
class Penulis:
    def __init__(self, nama):
        self.nama = nama


# B. Membuat class Buku dengan Composition
class Buku:
    def __init__(self, judul, penulis):
        self.judul = judul
        self.penulis = penulis  # Composition

    def info(self):
        return f"Buku: {self.judul}, Penulis: {self.penulis.nama}"


# C. Instansiasi objek dan mengakses data penulis
p = Penulis("Andrea Hirata")
b = Buku("Laskar Pelangi", p)

print(b.info())
print("Nama Penulis:", b.penulis.nama)
