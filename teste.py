from modulo import sobreNomeNaOrdem
import unittest

class NomeTest(unittest.TestCase):
    def test_sobrenomeNaOrdem(self):
        nomeCompleto = sobreNomeNaOrdem("João", "Madureira", "Silva")
        self.assertEqual(nomeCompleto, "João Silva Madureira")

    def test_sobrenomeNaOrdem(self):
        nomeCompleto = sobreNomeNaOrdem("Jõ", "Soares", "Braga")
        self.assertEqual(nomeCompleto, "Jõ Braga Soares")