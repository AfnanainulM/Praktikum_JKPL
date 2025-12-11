# import library
import pytest
from kalkulator import bagi, kategori_nilai, faktorial

# 1. statement coverage
# statement coverage memastikan setiap baris kkode telah dieksekusi minimal 1 kali
def test_bagi_statement():
    assert bagi(10, 2) == 5
    assert bagi(5, 0) == "Error: pembagi nol"

# 2. branch coverage
# branch coverage memastikan setiap percabangan telah diuji
def test_kategori_branch():
    assert kategori_nilai(85) == "A"
    assert kategori_nilai(75) == "B"
    assert kategori_nilai(40) == "C"

# path coverage
# path coverage memastikan seluruh alur eksekusi bekerja dengan benar
def test_faktorial_path():
    assert faktorial(-1) == None
    assert faktorial(0) == 1
    assert faktorial(1) == 1
    assert faktorial(5) == 120