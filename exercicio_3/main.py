import os
import random
import string
import unittest
import sys

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
)

from runner import executar_testes
from banco import ContaBancaria, GerenciadorContas

class TestBancoLogs(unittest.TestCase):
    def setUp(self):
        self.arq_contas = "contas.txt"
        self.arq_log = "transacoes.log"
        for f in [self.arq_contas, self.arq_log]:
            if os.path.exists(f): os.remove(f)

    def tearDown(self):
        for f in [self.arq_contas, self.arq_log]:
            if os.path.exists(f): os.remove(f)

    def test_banco(self):
        volume_contas = 20000
        gerenciador = GerenciadorContas()
        saldos_esperados = {}

        # Força o ContaBancaria a apontar para o nosso arquivo de log de teste se aceitar o parâmetro
        for _ in range(volume_contas):
            titular = "".join(random.choices(string.ascii_letters, k=10))
            saldo_inicial = round(random.uniform(10.0, 500.0), 2)
            
            conta = ContaBancaria(titular, saldo_inicial)
            gerenciador.adicionar_conta(conta)
            saldos_esperados[titular] = saldo_inicial

        # Operações aleatórias para estressar o log de auditoria
        titulares_lista = list(saldos_esperados.keys())
        total_operacoes = 3000
        for _ in range(total_operacoes):
            titular = random.choice(titulares_lista)
            conta = gerenciador.obter_conta(titular)
            valor = round(random.uniform(5.0, 50.0), 2)
            
            if random.choice([True, False]):
                conta.depositar(valor)
                saldos_esperados[titular] = round(saldos_esperados[titular] + valor, 2)
            else:
                # Evita saques maiores para não quebrar a lógica do oráculo
                if saldos_esperados[titular] >= valor:
                    conta.sacar(valor)
                    saldos_esperados[titular] = round(saldos_esperados[titular] - valor, 2)

        # Salva consolidado
        gerenciador.salvar_contas(self.arq_contas)

        # Verifica se o log registrou movimentos
        if not os.path.exists(self.arq_log) or os.path.getsize(self.arq_log) == 0:
            self.fail("Erro Crítico: O arquivo transacoes.log não foi alimentado em tempo real.")

        # Recarrega em nova estrutura
        novo_gerenciador = GerenciadorContas()
        novo_gerenciador.carregar_contas(self.arq_contas)

        total_divergentes = 0
        for titular, exp_saldo in saldos_esperados.items():
            conta_carregada = novo_gerenciador.obter_conta(titular)
            if not conta_carregada or abs(float(conta_carregada.saldo) - exp_saldo) > 0.02:
                total_divergentes += 1

        if total_divergentes > 0:
            pct = (total_divergentes / volume_contas) * 100
            self.fail(f"Divergência nos saldos consolidados. Divergências: {pct:.2f}% de erro")

if __name__ == "__main__":
    executar_testes(TestBancoLogs)