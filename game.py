secret_number = 999

while True:
    try:
        guess_number = int(input("Masukkan angka:"))
        if secret_number == guess_number:
            print ("Selamat! Tebakan Anda benar :o")
            break
        else:
            print ("Tebakan Anda salah, silakan coba lagi!")

except:
    print("Input salah")