import os
import random
import string
import unittest
import sys

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
)

from runner import executar_testes
from catalogo import Filme, Serie, Catalogo

class TestPolimorfismoMidias(unittest.TestCase):
    def setUp(self):
        self.filename = "catalogo.txt"
        if os.path.exists(self.filename): os.remove(self.filename)

    def tearDown(self):
        if os.path.exists(self.filename): os.remove(self.filename)

    def test_catalogo(self):
        volume = 40000
        catalogo_salvar = Catalogo()
        esperados = {}

        for i in range(volume):
            titulo = f"Midia_{i}"
            ano = random.randint(1980, 2026)
            genero = random.choice(["Sci-Fi", "Drama", "Ação", "Terror"])
            
            if random.choice([True, False]):
                duracao = random.randint(60, 220)
                midia = Filme(titulo, ano, genero, duracao)
                esperados[titulo] = ("FILME", ano, genero, duracao)
            else:
                temporadas = random.randint(1, 15)
                midia = Serie(titulo, ano, genero, temporadas)
                esperados[titulo] = ("SERIE", ano, genero, temporadas)
                
            catalogo_salvar.adicionar_midia(midia)

        catalogo_salvar.salvar_catalogo(self.filename)

        # Recarga
        catalogo_carregar = Catalogo()
        catalogo_carregar.carregar_catalogo(self.filename)

        # Busca lista interna dinamica do aluno
        mids_carregadas = (catalogo_carregar.midias if hasattr(catalogo_carregar, 'midias') 
                           else catalogo_carregar.lista if hasattr(catalogo_carregar, 'lista') else [])
        
        total_divergentes = 0
        if len(mids_carregadas) != volume:
            total_divergentes = abs(len(mids_carregadas) - volume)
        else:
            for m in mids_carregadas:
                if m.titulo not in esperados:
                    total_divergentes += 1
                    continue
                
                tipo_exp, ano_exp, gen_exp, spec_exp = esperados[m.titulo]
                
                # Valida se a instância da classe foi preservada corretamente no split
                if tipo_exp == "FILME":
                    if not isinstance(m, Filme) or int(m.duracao_minutos) != spec_exp:
                        total_divergentes += 1
                elif tipo_exp == "SERIE":
                    if not isinstance(m, Serie) or int(m.temporadas) != spec_exp:
                        total_divergentes += 1
                        
                if int(m.ano) != ano_exp or m.genero != gen_exp:
                    total_divergentes += 1

        if total_divergentes > 0:
            pct = (total_divergentes / volume) * 100
            self.fail(f"Erro de Polimorfismo. Instâncias incorretas ou corrompidas: {pct:.2f}% de erro")

if __name__ == "__main__":
    executar_testes(TestPolimorfismoMidias)