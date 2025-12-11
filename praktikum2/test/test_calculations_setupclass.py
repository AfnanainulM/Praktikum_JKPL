# Kelompok 3
# - Taufik Kursalam : 0110221041
# - Labib Hibatullah Arifin : 0110220210
# - Afnan Ainul Mardhiyyah : 0110222128

import unittest
from code.my_calculations import Calculations

class TestCalculationsWithSetup(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        print("\n [INFO] Menyiapkan objek berat hanya sekali...")
        cls.calc = Calculations(1_000_000, 500_000) # contoh objek berat
    
    def test_sum(self):
        self.assertEqual(self.calc.get_sum(), 1_500_000, "Hasil penjualan salah")

    def test_product(self):
        self.assertEqual(self.calc.get_product(), 500_000_000, "Hasil perkalian salah")
    
    def test_division(self):
        self.assertEqual(self.calc.get_quotient(), 2.0, "Hasil pembagian salah")
    
    if __name__ == '__main__':
        unittest.main(verbosity=2)