import os
import random
import string
import unittest
import sys

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
)

from runner import executar_testes
from rpg import Personagem, salvar_jogo, carregar_jogo

class TestSaveGameRPG(unittest.TestCase):
    def setUp(self):
        self.filename = "save.txt"
        if os.path.exists(self.filename): os.remove(self.filename)

    def tearDown(self):
        if os.path.exists(self.filename): os.remove(self.filename)

    def test_rpg(self):
        volume_testes = 10000
        erros = 0

        # Roda múltiplos testes sequenciais de mutação para garantir integridade estrutural
        for i in range(volume_testes):
            nome = f"Heroi_{i}"
            classe = random.choice(["Guerreiro", "Mago", "Ladino", "Clérigo"])
            nivel = random.randint(1, 99)
            vida = random.randint(100, 9999)
            
            # Inventário dinâmico separado por vírgulas internamente
            itens_pool = ["Espada", "Escudo", "Poção de Vida", "Pergaminho", "Anel Magico", "Capa"]
            inventario = random.sample(itens_pool, random.randint(1, 5))

            p_salvar = Personagem(nome, classe, nivel, vida, inventario)
            salvar_jogo(p_salvar, self.filename)

            # Carrega e valida reidratação do objeto
            p_carregado = carregar_jogo(self.filename)

            if not p_carregado:
                erros += 1
                continue

            if (p_carregado.nome != nome or 
                p_carregado.classe_rpg != classe or 
                int(p_carregado.nivel) != nivel or 
                int(p_carregado.vida) != vida or 
                not isinstance(p_carregado.inventario, list) or 
                sorted(p_carregado.inventario) != sorted(inventario)):
                erros += 1

        if erros > 0:
            pct = (erros / volume_testes) * 100
            self.fail(f"Falha ao serializar listas aninhadas no TXT. Erro: {pct:.2f}% de falha")

if __name__ == "__main__":
    executar_testes(TestSaveGameRPG)