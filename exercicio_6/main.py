import os
import random
import string
import unittest
import sys

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
)

from runner import executar_testes
from biblioteca import Livro, Usuario, SistemaBiblioteca

class TestBibliotecaRelacional(unittest.TestCase):
    def setUp(self):
        self.arq_livros = "livros.txt"
        self.arq_usuarios = "usuarios.txt"
        for f in [self.arq_livros, self.arq_usuarios]:
            if os.path.exists(f): os.remove(f)

    def tearDown(self):
        for f in [self.arq_livros, self.arq_usuarios]:
            if os.path.exists(f): os.remove(f)

    def test_biblioteca(self):
        volume_livros = 10000
        volume_usuarios = 5000
        
        sistema_salvar = SistemaBiblioteca()
        relacoes_esperadas = {} # id_usuario -> lista de id_livros

        for i in range(volume_livros):
            l_id = f"L-{i}"
            livro = Livro(l_id, f"Livro {i}", f"Autor {i}")
            sistema_salvar.cadastrar_livro(livro)

        for i in range(volume_usuarios):
            u_id = f"U-{i}"
            user = Usuario(u_id, f"Usuario {i}")
            sistema_salvar.cadastrar_usuario(user)
            relacoes_esperadas[u_id] = []

        # Realiza empréstimos aleatórios (máximo 3 por usuário)
        for u_id in relacoes_esperadas.keys():
            qtd_emprestimos = random.randint(0, 3)
            for _ in range(qtd_emprestimos):
                l_id = f"L-{random.randint(0, volume_livros-1)}"
                livro_obj = sistema_salvar.obter_livro(l_id)
                if livro_obj and livro_obj.disponivel:
                    sistema_salvar.realizar_emprestimo(u_id, l_id)
                    relacoes_esperadas[u_id].append(l_id)

        sistema_salvar.salvar_dados(self.arq_livros, self.arq_usuarios)

        # Recarrega do zero
        sistema_carregar = SistemaBiblioteca()
        sistema_carregar.carregar_dados(self.arq_livros, self.arq_usuarios)

        total_divergentes = 0
        for u_id, livros_exp in relacoes_esperadas.items():
            u_carregado = sistema_carregar.obter_usuario(u_id)
            if not u_carregado:
                total_divergentes += 1
                continue
                
            # Verifica se os objetos reais de Livros estão de fato anexados ao usuário
            livros_reais = u_carregado.livros_emprestados
            ids_carregados = [l.id for l in livros_reais if isinstance(l, Livro)]
            
            if sorted(ids_carregados) != sorted(livros_exp):
                total_divergentes += 1

        if total_divergentes > 0:
            pct = (total_divergentes / volume_usuarios) * 100
            self.fail(f"Chaves estrangeiras não resolvidas. Objetos desvinculados: {pct:.2f}% de erro")

if __name__ == "__main__":
    executar_testes(TestBibliotecaRelacional)