# Program menghitung faktorial dari sebuah bilangan

# Input bilangan dari pengguna
n = int(input("Masukkan bilangan: "))

# Inisialisasi hasil faktorial
faktorial = 1

# Loop untuk menghitung faktorial
for i in range(1, n + 1):
    faktorial *= i

# Tampilkan hasil
print("Faktorial dari", n, "adalah", faktorial)