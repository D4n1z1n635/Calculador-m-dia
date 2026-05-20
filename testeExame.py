import unittest
from exame import Prova

class ProvaTest(unittest.TestCase):

    def setUp(self):
        self.questao = "O que aprendem os alunos da Crtl+Play?"
        self.resposta = "Programação, Robótica"
        self.p = Prova()
        self.p.armazena_Questao_Resposta(self.questao, self.resposta)

    def test_armazena_Questao_Resposta(self):
        self.assertIn("O que aprendem os alunos da Crtl+Play?",self.p.questoes)

    def test_armazenaResposta(self):
        self.assertIn("Programação, Robótica", self.p.respostas)

unittest.main(argv=[''], exit=False)