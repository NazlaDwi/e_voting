from modul.utils import baca_file, simpan_file

FILE = "data/pemilih.json"

def tambah_pemilih():
    data = baca_file(FILE)

    id_pemilih = input("ID Pemilih : ")

    for p in data:
        if p["id"] == id_pemilih:
            print("ID sudah digunakan!")
            return

    nama = input("Nama : ")
    jurusan = input("Jurusan : ")

    pemilih = {
        "id": id_pemilih,
        "nama": nama,
        "jurusan": jurusan,
        "sudah_memilih": False
    }

    data.append(pemilih)
    simpan_file(FILE, data)

    print("Pemilih berhasil ditambahkan")