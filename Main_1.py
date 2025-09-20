from typing import Final

import random

# Membuat dua angka acak
angka1 = random.randint(1, 100)
angka2 = random.randint(1, 100)

# Menampilkan soal ke pengguna
print(f"Berapakah {angka1} + {angka2}?")
jawaban = int(input("Jawaban Anda: "))

# Mengecek jawaban
if jawaban == angka1 + angka2:
    print("Benar!")
else:
    print(f"Salah. Jawaban yang benar adalah {angka1 + angka2}")

# Game Tebak Angka dengan batas 6 kali tebakan
print("\n=== Game Tebak Angka ===")
angka_rahasia = random.randint(1, 30)
jumlah_tebakan = 0
maks_tebakan = 6
while jumlah_tebakan < maks_tebakan:
    tebakan = int(input(f"Tebak angka antara 1-30 (Percobaan ke-{jumlah_tebakan+1}): "))
    jumlah_tebakan += 1
    if tebakan < angka_rahasia:
        print("Terlalu kecil!")
    elif tebakan > angka_rahasia:
        print("Terlalu besar!")
    else:
        print(f"Selamat! Anda benar. Angkanya adalah {angka_rahasia}.")
        print(f"Jumlah tebakan: {jumlah_tebakan}")
        break
else:
    print(f"Maaf, kesempatan habis. Angka yang benar adalah {angka_rahasia}.")



# game perkalian
 
    print("Selamat datang di permainan perkalian!")
print("Saya akan memberikan dua angka, dan Anda harus menghitungnya!.")


import random

angka1 = random.randint(1, 100)
angka2 = random.randint(1, 10)

print(f'berapakah {angka1} * {angka2}?')
jawaban = int(input('jawaban anda: '))


if jawaban == angka1 * angka2:
    print ("benar!")
else: print(f'salah. jawaban yang benar adalah {angka1 * angka2}')


# Game Soal Integral dengan angka random
from sympy import symbols, integrate, simplify
x = symbols('x')

print("\n=== Game Soal Integral ===")
# Membuat soal integral acak: ax^n, a dan n random
import random as rnd
pangkat = rnd.randint(1, 5)
koefisien = rnd.randint(1, 20)
soal = koefisien * x**pangkat
hasil = integrate(soal, x)
print(f"Hitunglah integral dari: {koefisien}*x^{pangkat} dx")
jawaban_user = input("Masukkan jawaban Anda (misal: 2*x**3/3 +c): ")
try:
    jawaban_user_simplified = simplify(jawaban_user)
    if simplify(jawaban_user_simplified - hasil) == 0:
        print("Benar!")
    else:
        print(f"Salah. Jawaban yang benar adalah: {hasil}")
except Exception as e:
    print("Format jawaban tidak dikenali. Contoh: 2*x**3/3 +C")

