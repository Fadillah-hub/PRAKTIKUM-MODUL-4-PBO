
class Mahasiswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def __str__(self):
        return f"Nama: {self.nama}, Nilai: {self.nilai}"

    def __gt__(self, other):
        return self.nilai > other.nilai

    def __add__(self, other):
        return self.nilai + other.nilai

    def __mul__(self, faktor):
        return self.nilai * faktor

    # a. Method __len__
    def __len__(self):
        return len(self.nama)

    # b. Method __eq__
    def __eq__(self, other):
        return self.nilai == other.nilai


# c. Membuat objek Mahasiswa
m1 = Mahasiswa("Pouster", 80)
m2 = Mahasiswa("Ahmad", 90)
m3 = Mahasiswa("Budi", 80)

# Representasi string
print("=== Data Mahasiswa ===")
print(m1)
print(m2)
print(m3)

# Menampilkan panjang nama
print("\n=== Panjang Nama ===")
print(len(m1))
print(len(m2))

# Perbandingan kesetaraan nilai
print("\n=== Perbandingan Nilai ===")
print("m1 == m2:", m1 == m2)
print("m1 == m3:", m1 == m3)

# Operasi matematika
print("\n=== Operasi Matematika ===")
print("m1 + m2 =", m1 + m2)
print("m1 * 2 =", m1 * 2)

# Mengurutkan mahasiswa berdasarkan nilai
print("\n=== Urutan Mahasiswa ===")
list_mahasiswa = [m1, m2, m3]

mahasiswa_urut = sorted(
    list_mahasiswa,
    key=lambda x: x.nilai
)

for mahasiswa in mahasiswa_urut:
    print(mahasiswa)
