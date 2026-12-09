
# a. Custom exception untuk umur tidak valid
class UmurTidakValidError(Exception):
    """Kesalahan untuk umur yang tidak masuk akal."""
    pass


# b. Custom exception untuk umur terlalu muda
class UmurTerlaluMudaError(UmurTidakValidError):
    pass


# c. Custom exception untuk umur terlalu tua
class UmurTerlaluTuaError(UmurTidakValidError):
    pass


# e. Custom exception untuk akun yang tidak diizinkan
class AkunTidakDiizinkanError(Exception):
    pass


def set_umur(umur):
    if umur < 5:
        raise UmurTerlaluMudaError("Umur minimal adalah 5 tahun!")

    if umur > 100:
        raise UmurTerlaluTuaError("Umur maksimal adalah 100 tahun!")

    return umur


# e. Fungsi daftar akun
def daftar_akun(umur):
    if umur < 18:
        raise AkunTidakDiizinkanError(
            "Akun tidak diizinkan! Umur minimal untuk mendaftar adalah 18 tahun."
        )

    return "Akun berhasil didaftarkan."


# d. Input berulang hingga mendapat umur valid
if __name__ == "__main__":
    while True:
        try:
            u = int(input("Masukkan umur: "))
            umur = set_umur(u)

        except ValueError:
            print("Input harus berupa bilangan bulat!")
            print("Silakan masukkan kembali.\n")

        except UmurTerlaluMudaError as e:
            print(e)
            print("Silakan masukkan kembali.\n")

        except UmurTerlaluTuaError as e:
            print(e)
            print("Silakan masukkan kembali.\n")

        else:
            print("Umur berhasil disimpan:", umur)
            break

    # Memeriksa kelayakan pendaftaran akun
    try:
        hasil = daftar_akun(umur)
        print(hasil)

    except AkunTidakDiizinkanError as e:
        print(e)
