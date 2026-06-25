import os
import random
import string
import unittest
import sys

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
)

from runner import executar_testes
from tarefas import Tarefa, ListaTarefas

class TestGerenciadorTarefas(unittest.TestCase):
    def setUp(self):
        self.filename = "tarefas.txt"
        if os.path.exists(self.filename): os.remove(self.filename)

    def tearDown(self):
        if os.path.exists(self.filename): os.remove(self.filename)

    def test_tarefas(self):
        volume_total = 40000
        lista_salvar = ListaTarefas()
        esperados = {}

        for i in range(volume_total):
            titulo = f"Tarefa_{i}"
            desc = "".join(random.choices(string.ascii_letters, k=15))
            prioridade = random.choice(["Alta", "Média", "Baixa"])
            concluida_inicial = False

            tarefa = Tarefa(titulo, desc, prioridade, concluida_inicial)
            lista_salvar.adicionar(tarefa)
            esperados[titulo] = [desc, prioridade, concluida_inicial]

        # Conclui metade das tarefas aleatoriamente para testar conversão da string "True"/"False"
        titulos_para_concluir = random.sample(list(esperados.keys()), volume_total // 2)
        for t in titulos_para_concluir:
            lista_salvar.concluir(t)
            esperados[t][2] = True

        lista_salvar.salvar(self.filename)

        # Recarga
        lista_carregar = ListaTarefas()
        lista_carregar.carregar(self.filename)

        total_divergentes = 0
        for titulo, dados_exp in esperados.items():
            t_carregada = lista_carregar.obter_tarefa(titulo)
            if not t_carregada:
                total_divergentes += 1
                continue
            
            # Garante que o tipo lido é um bool real e os valores coincidem
            if (t_carregada.descricao != dados_exp[0] or 
                t_carregada.prioridade != dados_exp[1] or 
                not isinstance(t_carregada.concluida, bool) or 
                t_carregada.concluida != dados_exp[2]):
                total_divergentes += 1

        if total_divergentes > 0:
            pct = (total_divergentes / volume_total) * 100
            self.fail(f"Falha na conversão ou leitura de dados estruturados. Erro: {pct:.2f}%")

if __name__ == "__main__":
    executar_testes(TestGerenciadorTarefas)