import json

def baca_file(nama_file):
    try:
        with open(nama_file, "r") as file:
            return json.load(file)
    except:
        return []

def simpan_file(nama_file, data):
    with open(nama_file, "w") as file:
        json.dump(data, file, indent=4)