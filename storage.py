import json
from siswa import Siswa


def simpan_siswa(data_siswa):
    data_json = []

    for siswa in data_siswa:
        data = {
            "nama": siswa.nama,
            "nilai": siswa.nilai
        }

        data_json.append(data)

    with open("data_siswa.json", "w") as file:
        json.dump(data_json, file, indent=4)

def muat_siswa():
    with open("data_siswa.json", "r") as file:
        data_json = json.load(file)
    # list kosong ni untuk menampung object siswanya
    daftar_siswa = []

    for data in data_json:# for ini untuk mengambil data siswa dari json satu per satu
        siswa = Siswa(data["nama"], data["nilai"])
        daftar_siswa.append(siswa)

    return daftar_siswa # yah untuk mengembalikan daftar yang sudahj berisi object siswanya