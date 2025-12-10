from tools import my_tools as alat
def start():
    while True:
        # 1. Minta Pilihan
        pilihan = input("\nPilih menu (1-4): ")

        # 2. Logika Cabang (If/Else)
        if pilihan == "1":
            print("--- Mode Kalkulator ---")
            # --- PERBAIKAN DI SINI ---
            # Kita harus minta input angka dulu ke user
            try:
                angka1 = float(input("Masukkan angka pertama: "))
                angka2 = float(input("Masukkan angka kedua: "))
                operasi = input("Pilih operasi (+, -, *, /): ")
                if operasi == "+":
                    print("Hasil:", alat.tambah(angka1, angka2))
                elif operasi == "-":
                    print("Hasil:", alat.kurang(angka1, angka2))
                elif operasi == "*":
                    print("Hasil:", alat.kali(angka1, angka2))
                elif operasi == "/":
                    print("Hasil:", alat.bagi(angka1, angka2))
                else:
                    print("Operasi tidak dikenal!")
            except ValueError:
                print("Error: Masukkan angka, jangan huruf!")
            
        elif pilihan == "2":
            kata = input("Masukkan kata: ")
            # Panggil function cek_palindrom dari 'alat'
            hasil = alat.cek_palindrom(kata)
            if hasil == True:
                print("Ya! Itu Palindrom.")
            else:
                print("Bukan Palindrom.")
            
        elif pilihan == "3":
            print("--- Mode Statistik ---")
            input_user = input("Masukkan angka dipisah spasi (cth: 10 20 30): ")
            
            try:
                # Trik mengubah "10 20 30" jadi list [10, 20, 30]
                list_angka = [int(x) for x in input_user.split()] 
                
                # Panggil Class
                mesin_hitung = alat.AngkaStatistik(list_angka)
                print("Rata-rata: ", mesin_hitung.rata_rata())
            except ValueError:
                print("Error: Pastikan masukkan angka dipisah spasi!")

        elif pilihan == "4":
            print("Sampai jumpa!")
            break # Membunuh Loop (Keluar program)
            
        else:
            print("Pilihan tidak ada. Coba lagi.")

if __name__ == "__main__":
    start()
