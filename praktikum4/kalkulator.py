# pembagian
def bagi(a, b):
    if b == 0:
        return "Error: pembagi nol"
    return a / b

# klasifikasi nilai
def kategori_nilai(nilai):
    if nilai >= 80:
        return "A"
    elif nilai >= 60:
        return "B"
    else:
        return "C"

# faktorial
def faktorial(n):
    if n < 0:
        return None
    if n == 0 or n == 1:
        return 1
    hasil = 1
    for i in range(2, n + 1):
        hasil *= i        
    return hasil          
