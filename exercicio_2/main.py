import os
import random
import string
import unittest
import sys

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
)

from runner import executar_testes
from estoque import Produto, Estoque

class TestControleEstoque(unittest.TestCase):
    def setUp(self):
        self.filename = "estoque.txt"
        if os.path.exists(self.filename): os.remove(self.filename)

    def tearDown(self):
        if os.path.exists(self.filename): os.remove(self.filename)

    def test_estoque(self):
        volume_total = 10000
        estoque_salvar = Estoque()
        esperados = {}

        for i in range(volume_total):
            p_id = f"PROD_{i:05d}"
            nome = "".join(random.choices(string.ascii_letters, k=8))
            preco = round(random.uniform(0.5, 2000.0), 2)
            qtd = random.randint(1, 1000)

            produto = Produto(p_id, nome, preco, qtd)
            estoque_salvar.adicionar_produto(produto)
            
            # Armazena no oráculo em memória para validação rápida O(1)
            esperados[p_id] = (nome, preco, qtd)

        # Gravação massiva via TXT puro
        estoque_salvar.salvar_estoque(self.filename)

        # Processamento do arquivo gerado
        estoque_carregar = Estoque()
        estoque_carregar.carregar_estoque(self.filename)
        produtos_computados = estoque_carregar.produtos
        
        # Calcula divergências elemento por elemento
        total_divergentes = 0

        if len(produtos_computados) != volume_total:
            total_divergentes = volume_total
        else:
            for p in produtos_computados:
                if p.id in esperados:
                    exp_nome, exp_preco, exp_qtd = esperados[p.id]
                    # Verifica correspondência exata de strings, floats e inteiros
                    if p.nome != exp_nome or abs(p.preco - exp_preco) > 0.01 or p.quantidade != exp_qtd:
                        total_divergentes += 1
                else:
                    total_divergentes += 1

        if total_divergentes > 0:
            pct = (total_divergentes / volume_total) * 100
            self.fail(f"Divergência nos dados. divergencias: {pct:.2f}% de erro")

if __name__ == "__main__":
    executar_testes(TestControleEstoque)