class Siswa:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai

    def kelulusan(self):
        if self.nilai >= 85:
            return "Selamat kamu telah lulus"
        return "anda tidak lulus"

    def ubah_nilai(self, nilai_baru):
        self.nilai = nilai_baru

