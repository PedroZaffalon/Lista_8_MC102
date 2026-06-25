import os
import random
import unittest
import sys

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
)

from runner import executar_testes
from log_parser import LogParser

class TestAnalisadorLogs(unittest.TestCase):
    def setUp(self):
        self.arq_entrada = "server.log"
        self.arq_saida = "relatorio.txt"
        for f in [self.arq_entrada, self.arq_saida]:
            if os.path.exists(f): os.remove(f)

    def tearDown(self):
        for f in [self.arq_entrada, self.arq_saida]:
            if os.path.exists(f): os.remove(f)

    def test_log_parser(self):
        volume_linhas = 10000
        niveis = ["INFO", "DEBUG", "ERROR", "CRITICAL"]
        
        mensagens_alerta_esperadas = []

        with open(self.arq_entrada, "w", encoding="utf-8") as f:
            for i in range(volume_linhas):
                lvl = random.choice(niveis)
                timestamp = f"2026-06-24 15:{i:04d}"
                msg = f"Mensagem de teste evento id {i}"
                
                # Monta exatamente no padrão esperado do enunciado
                f.write(f"{lvl} - {timestamp} - {msg}\n")
                
                if lvl in ["ERROR", "CRITICAL"]:
                    mensagens_alerta_esperadas.append(msg)

        # Execução do código do aluno
        parser = LogParser()
        parser.analisar_arquivo(self.arq_entrada)
        parser.gerar_relatorio(self.arq_saida)

        if not os.path.exists(self.arq_saida):
            self.fail("O arquivo de relatório final de alertas não foi gerado.")

        # Leitura e verificação do relatório gerado pelo aluno
        alertas_detectados = 0
        with open(self.arq_saida, "r", encoding="utf-8") as f:
            linhas_relatorio = f.readlines()
            for linha in linhas_relatorio:
                # Procura pelas mensagens oráculo contidas na linha limpa
                for msg_exp in mensagens_alerta_esperadas:
                    if msg_exp in linha:
                        alertas_detectados += 1
                        break

        total_esperado = len(mensagens_alerta_esperadas)
        if alertas_detectados != total_esperado:
            diff = abs(total_esperado - alertas_detectados)
            pct = (diff / total_esperado) * 100
            self.fail(f"Filtro incorreto. Deixou passar logs comuns ou omitiu alertas cruciais: {pct:.2f}% de erro")

if __name__ == "__main__":
    executar_testes(TestAnalisadorLogs)