from modul.utils import baca_file

FILE_PEMILIH = "data/pemilih.json"
FILE_CALON = "data/calon.json"

def hasil_sementara():
    calon = baca_file(FILE_CALON)

    print("\nHASIL SEMENTARA")

    for c in calon:
        print(c["nama"], "-", c["jumlah_suara"], "suara")


def statistik():
    pemilih = baca_file(FILE_PEMILIH)
    calon = baca_file(FILE_CALON)

    total = len(pemilih)

    sudah = 0

    for p in pemilih:
        if p["sudah_memilih"]:
            sudah += 1

    if total > 0:
        persen = (sudah / total) * 100
    else:
        persen = 0

    pemenang = max(calon, key=lambda x: x["jumlah_suara"]) if calon else None

    print("\nSTATISTIK PEMILU")
    print("Total Pemilih :", total)
    print("Sudah Memilih :", sudah)
    print("Partisipasi :", round(persen, 2), "%")

    if pemenang:
        print("Suara Terbanyak :", pemenang["nama"])