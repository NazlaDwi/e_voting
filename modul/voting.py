from modul.utils import baca_file, simpan_file

FILE_PEMILIH = "data/pemilih.json"
FILE_CALON = "data/calon.json"

def lakukan_voting():
    pemilih = baca_file(FILE_PEMILIH)
    calon = baca_file(FILE_CALON)

    id_pemilih = input("Masukkan ID Pemilih : ")

    for p in pemilih:
        if p["id"] == id_pemilih:

            if p["sudah_memilih"]:
                print("Anda sudah memilih!")
                return

            print("\nDaftar Calon:")
            for c in calon:
                print(f"{c['id']} - {c['nama']}")

            id_calon = input("Masukkan ID Calon yang dipilih : ")

            for c in calon:
                if c["id"] == id_calon:
                    c["jumlah_suara"] += 1
                    p["sudah_memilih"] = True

                    simpan_file(FILE_PEMILIH, pemilih)
                    simpan_file(FILE_CALON, calon)

                    print("Voting berhasil!")
                    return

            print("Calon tidak ditemukan!")
            return

    print("Pemilih tidak ditemukan!")


def tampilkan_hasil():
    calon = baca_file(FILE_CALON)

    print("\n===== HASIL SEMENTARA =====")

    if len(calon) == 0:
        print("Belum ada calon yang terdaftar.")
        return

    for c in calon:
        print(f"{c['nama']} : {c['jumlah_suara']} suara")