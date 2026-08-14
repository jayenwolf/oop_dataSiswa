from siswa import Siswa

def tampilkan_siswa(data_siswa):
    for siswa in data_siswa:
        print(siswa.nama, siswa.nilai, siswa.kelulusan())

def cari_siswa(data_siswa, nama_dicari):
    for siswa in data_siswa:
        if siswa.nama == nama_dicari:
            print(siswa.nama, siswa.nilai, siswa.kelulusan())
            return
    print("Siswa tidak ditemukan")
# cari_siswa(daftar_siswa, "Budi")

def tambah_siswa(data_siswa, nama, nilai):
    siswa_baru = Siswa(nama, nilai)
    data_siswa.append(siswa_baru)


def hapus_siswa(data_siswa, nama_dicari):
    for siswa in data_siswa:
        if siswa.nama == nama_dicari:
            data_siswa.remove(siswa)
            print("data sudah berhasil terhapus")

def ubah_nilai_siswa(data_siswa, nama_dicari, nilai_baru):
    for siswa in data_siswa:
        if siswa.nama == nama_dicari:
            siswa.ubah_nilai(nilai_baru)
            print("Nilai sudah berhasil diubah")

