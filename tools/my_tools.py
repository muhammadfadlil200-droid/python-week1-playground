def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    if b == 0:
        return "Error: Pembagian dengan nol tidak diperbolehkan"
    return a / b

def cek_ganjil(angka):
    return angka % 2 != 0

def rata_rata(data):
    if not data:
        return 0
    return sum(data) / len(data)

def cek_palindrom(kata):
    if not isinstance(kata, str):
        return False
    # Hapus spasi dan ubah ke lowercase untuk cek palindrom yang lebih robust
    clean_kata = "".join(kata.split()).lower()
    return clean_kata == clean_kata[::-1]

class AngkaStatistik:
    def __init__(self, data):
        self.data = data

    def rata_rata(self):
        if not self.data:
            return 0
        return sum(self.data) / len(self.data)
