# exercicio_02_estoque/main.py
import os
import random
import unittest
import sys

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
)
from runner import executar_testes
from estoque import Produto, Estoque

class TestControleEstoque(unittest.TestCase):
    def setUp(self):
        self.filename = "estoque.csv"
        if os.path.exists(self.filename): os.remove(self.filename)

    def tearDown(self):
        if os.path.exists(self.filename): os.remove(self.filename)

    def test_estoque(self):
        volume_total = 1000
        erros = 0
        estoque_orig = Estoque()
        dados_controle = {}

        for i in range(volume_total):
            p_id = f"ID_{i}"
            nome = f"Prod_{i}"
            preco = round(random.uniform(1.99, 100.00), 2)
            qtd = random.randint(0, 100)
            
            estoque_orig.adicionar_produto(Produto(p_id, nome, preco, qtd))
            dados_controle[p_id] = (nome, preco, qtd)

        estoque_orig.salvar_estoque(self.filename)

        novo_estoque = Estoque()
        novo_estoque.carregar_estoque(self.filename)
        
        # Validando e contando divergências passíveis de erro percentual
        for prod in novo_estoque.produtos:
            if prod.id in dados_controle:
                nome_esp, preco_esp, qtd_esp = dados_controle[prod.id]
                if prod.nome != nome_esp or prod.preco != preco_esp or prod.quantidade != qtd_esp:
                    erros += 1
            else:
                erros += 1

        if erros > 0:
            pct = (erros / volume_total) * 100
            self.fail(f"Falha na integridade do CSV. divergencias: {pct:.2f}% de erro")

if __name__ == "__main__":
    executar_testes(TestControleEstoque)