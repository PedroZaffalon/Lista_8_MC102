import os
import random
import unittest
import sys

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
)

from runner import executar_testes
from urna import Candidato, UrnaEletronica

class TestUrnaAuditoria(unittest.TestCase):
    def setUp(self):
        self.arq_auditoria = "auditoria.txt"
        self.arq_resultado = "resultado.txt"
        for f in [self.arq_auditoria, self.arq_resultado]:
            if os.path.exists(f): os.remove(f)

    def tearDown(self):
        for f in [self.arq_auditoria, self.arq_resultado]:
            if os.path.exists(f): os.remove(f)

    def test_urna_fluxo_auditoria_ranking(self):
        urna = UrnaEletronica(self.arq_auditoria)
        
        c1 = Candidato(10, "Candidato 1")
        c2 = Candidato(20, "Candidato 2")
        c3 = Candidato(30, "Candidato 3")
        
        urna.cadastrar_candidato(c1)
        urna.cadastrar_candidato(c2)
        urna.cadastrar_candidato(c3)

        
        pool_votos = ([10] * 4500) + ([20] * 3200) + ([30] * 1200)
        random.shuffle(pool_votos)

        for voto in pool_votos:
            urna.votar(voto)

        # 1. Validação da escrita em tempo real na auditoria temporária
        if not os.path.exists(self.arq_auditoria):
            self.fail("Erro de Segurança: O arquivo de auditoria instantâneo não foi gerado.")
        
        with open(self.arq_auditoria, "r", encoding="utf-8") as f:
            linhas_auditoria = f.readlines()
        
        if len(linhas_auditoria) != len(pool_votos):
            self.fail("A quantidade de linhas gravadas na auditoria diverge da realidade de votos disparados.")

        # 2. Geração do ranking final ordenado
        urna.gerar_resultado_txt(self.arq_resultado)

        if not os.path.exists(self.arq_resultado):
            self.fail("O arquivo de resultado final não foi exportado.")

        # Leitura do ranking e validação da ordenação decrescente rigorosa
        votos_ordenados_sistema = []
        with open(self.arq_resultado, "r", encoding="utf-8") as f:
            for linha in f:
                if linha.strip():
                    parts = linha.strip().split(";")
                    votos_ordenados_sistema.append(int(parts[2]))

        # Oráculo da classificação correta
        ranking_correto = [4500, 3200, 1200]
        
        if votos_ordenados_sistema != ranking_correto:
            self.fail("Erro de Classificação: Os candidatos não foram listados em ordem estritamente decrescente de votos.")

if __name__ == "__main__":
    executar_testes(TestUrnaAuditoria)