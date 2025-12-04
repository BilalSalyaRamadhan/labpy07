Nama: Bilal Salya Ramadhan
Kelas: TI.25.A.2
NIM:312510178

class DaftarNilaiMahasiswa:
    def __init__(self):
        self.data = {}
    def tambah(self, nama, nilai):
        self.data[nama] = nilai
        print(f"Data untuk {nama} berhasil ditambahkan.")
    def tampilkan(self):
        if not self.data:
            print("Belum ada data.")
            return
    print("\nDaftar Nilai Mahasiswa:")
    for nama, nilai in self.data.items():
        print(f"- {nama}: {nilai}")
    def hapus(self, nama):
        if nama in self.data:
            del self.data[nama]
            print(f"Data {nama} berhasil dihapus.")
        else:
            print(f"Data {nama} tidak ditemukan.")
    def ubah(self, nama, nilai_baru):
        if nama in self.data:
            self.data[nama] = nilai_baru
            print(f"Data {nama} berhasil diubah.")
        else:
            print(f"Data {nama} tidak ditemukan.")


# Contoh penggunaan
if __name__ == "__main__":
    daftar = DaftarNilaiMahasiswa()
    daftar.tambah("Syaa", 90)
    daftar.tambah("Dewi", 85)
    daftar.tampilkan()
    daftar.ubah("Syaa", 95)
    daftar.hapus("Dewi")
    daftar.tampilkan()