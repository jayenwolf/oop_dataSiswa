from siswa import Siswa

from sistem_siswa import (
    tampilkan_siswa,
    cari_siswa,
    tambah_siswa,
    hapus_siswa,
    ubah_nilai_siswa
)
from storage import simpan_siswa, muat_siswa

daftar_siswa = muat_siswa()

while True:
    print("\n=== SISTEM DATA SISWA ===")
    print("1. Tampilkan semua siswa")
    print("2. Cari siswa")
    print("3. Tambah siswa")
    print("4. Ubah nilai siswa")
    print("5. Hapus siswa")
    print("0. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        tampilkan_siswa(daftar_siswa)

    elif pilihan == "2":
        nama_dicari = input("Masukkan nama siswa: ")
        cari_siswa(daftar_siswa, nama_dicari)

    elif pilihan == "3":
        nama = input("masukkan nama siswa: ")
        nilai= int(input("masukkan nilai siswa: "))
        tambah_siswa(daftar_siswa, nama, nilai)
        simpan_siswa(daftar_siswa)

    elif pilihan == "4":
        nama_dicari = input("masukan nama siswa: ")
        nilai_baru = int(input("Masukan nilai siswa: "))
        ubah_nilai_siswa(daftar_siswa, nama_dicari, nilai_baru)
        simpan_siswa(daftar_siswa)

    elif pilihan == "5":
        nama_dicari = input("Masukkan nama siswa: ")
        hapus_siswa(daftar_siswa, nama_dicari)
        simpan_siswa(daftar_siswa)
    elif pilihan == "0":
        print("keluar dari program")
        break

    else:
        print("Menu yang anda pilih salah")
