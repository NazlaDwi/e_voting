from modul.utils import baca_file, simpan_file

FILE = "data/calon.json"

def tambah_calon():
    data = baca_file(FILE)

    id_calon = input("ID Calon : ")
    nama = input("Nama Calon : ")
    visi = input("Visi Misi : ")

    calon = {
        "id": id_calon,
        "nama": nama,
        "visi": visi,
        "jumlah_suara": 0
    }

    data.append(calon)

    simpan_file(FILE, data)

    print("Calon berhasil ditambahkan")