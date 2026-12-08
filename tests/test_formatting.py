
import unittest

from formatting import formatar_valor_centavos


class TestFormatacao(unittest.TestCase):

    def test_valor_inteiro(self):
        self.assertEqual(
            formatar_valor_centavos(1500),
            "15,00"
        )

    def test_valor_com_milhar(self):
        self.assertEqual(
            formatar_valor_centavos(125050),
            "1.250,50"
        )

    def test_valor_negativo(self):
        self.assertEqual(
            formatar_valor_centavos(-2500),
            "-25,00"
        )

    def test_valor_zero(self):
        self.assertEqual(
            formatar_valor_centavos(0),
            "0,00"
        )


if __name__ == "__main__":
    unittest.main()
