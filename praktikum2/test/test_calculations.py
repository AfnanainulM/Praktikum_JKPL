# Kelompok 3
# - Taufik Kursalam : 0110221041
# - Labib Hibatullah Arifin : 0110220210
# - Afnan Ainul Mardhiyyah : 0110222128

import unittest
from code.my_calculations import Calculations

class TestCalculations(unittest.TestCase):
    def setUp(self):
        self.calc = Calculations(8, 2)

    #test penjumlahan
    #def test_sum(self):
    #    self.assertEqual(self.calc.get_sum(), 10, 'Penjumlahan tidak sesuai')

    # test penjumlahan yang salah 
    def test_sum(self):
       self.assertEqual(self.calc.get_sum(), 1000, 'Penjumlahan tidak sesuai')

    # test pengurangan
    def test_diff(self):
        self.assertEqual(self.calc.get_difference(), 6, 'Pengurangan tidak sesuai')

    # test perkalian
    def test_product(self):
        self.assertEqual(self.calc.get_product(), 16, 'Perkalian tidak sesuai')

    # test pembagian
    def test_quotient(self):
        self.assertEqual(self.calc.get_quotient(), 4, 'Pembagian tidak sesuai')

    # error handling 
    def test_zero_division(self):
        with self.assertRaises(ZeroDivisionError):
            Calculations(10, 0).get_quotient()
    
if __name__ == '__main__':
    unittest.main()

    