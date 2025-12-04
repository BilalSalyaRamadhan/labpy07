Nama: Bilal Salya Ramadhan
Kelas: TI.25.A.2
NIM:312510178

# Diagram Class
classDiagram
    class DaftarNilaiMahasiswa {
        - data: dict
        + tambah(nama, nilai)
        + tampilkan()
        + hapus(nama)
        + ubah(nama, nilai_baru)
    }

# Penjelasan Program

Program ini menggunakan sebuah class bernama DaftarNilaiMahasiswa yang memiliki atribut dan beberapa method:

Atribut:
- data → dictionary untuk menyimpan nama mahasiswa sebagai key dan nilai sebagai value.

Method:
1. tambah(nama, nilai)
    - Menambahkan data mahasiswa baru ke dictionary.
2. tampilkan()
    -mMenampilkan seluruh daftar nilai mahasiswa.
3. hapus(nama)
    - Menghapus data mahasiswa berdasarkan nama.
4. ubah(nama, nilai_baru)
    - Mengubah nilai mahasiswa berdasarkan nama.

Program ini sederhana dan dapat dikembangkan menjadi versi yang lebih kompleks, misalnya dengan input dari pengguna atau penyimpanan ke file.