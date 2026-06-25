# exercicio_01_alunos/main.py
import os
import random
import string
import unittest
import sys

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
)

from runner import executar_testes
from aluno import Aluno, salvar_aluno, listar_aprovados

class TestGerenciadorNotas(unittest.TestCase):
    def setUp(self):
        self.filename = "alunos.txt"
        if os.path.exists(self.filename): os.remove(self.filename)

    def tearDown(self):
        if os.path.exists(self.filename): os.remove(self.filename)

    def test_alunos(self):
        volume_total = 10000
        
        aprovados_esperados = []
        for _ in range(volume_total):
            nome = "".join(random.choices(string.ascii_letters, k=8))
            nota1 = round(random.uniform(0.0, 10.0), 1)
            nota2 = round(random.uniform(0.0, 10.0), 1)
            
            aluno = Aluno(nome, nota1, nota2)
            salvar_aluno(aluno, self.filename)
            
            if (nota1 + nota2) / 2 >= 7.0:
                aprovados_esperados.append(nome)

        # Processamento do arquivo gerado
        aprovados_computados = listar_aprovados(self.filename)
        
        # Calcula divergências elemento por elemento
        total_divergentes = 0

        if len(aprovados_computados) != len(aprovados_esperados):
            total_divergentes = len(aprovados_esperados)
        else:
            total_divergentes = len(set(aprovados_esperados).symmetric_difference(set(aprovados_computados)))
        if total_divergentes > 0:
            pct = (total_divergentes / len(aprovados_esperados)) * 100
            self.fail(f"Divergência nos dados. divergencias: {pct:.2f}% de erro")

if __name__ == "__main__":
    executar_testes(TestGerenciadorNotas)