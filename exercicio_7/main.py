import os
import random
import string
import unittest
import sys

sys.path.append(
    os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
)

from runner import executar_testes
from agenda import Contato, Agenda

class TestAgendaContatos(unittest.TestCase):
    def setUp(self):
        self.filename = "agenda.txt"
        if os.path.exists(self.filename): os.remove(self.filename)

    def tearDown(self):
        if os.path.exists(self.filename): os.remove(self.filename)

    def test_agenda(self):
        volume = 60000
        agenda_salvar = Agenda()
        esperados = {}

        for i in range(volume):
            nome = f"Contato_{i}"
            tel = f"9{random.randint(10000000, 99999999)}"
            email = f"user_{i}@provedor.com"
            
            contato = Contato(nome, tel, email)
            agenda_salvar.adicionar_contato(contato)
            esperados[nome] = (tel, email)

        # Aceita salvar_contatos ou salvar_json devido ao nome legado da pasta
        if hasattr(agenda_salvar, 'salvar_contatos'):
            agenda_salvar.salvar_contatos(self.filename)
        else:
            agenda_salvar.salvar_json(self.filename)

        # Recarga
        agenda_carregar = Agenda()
        if hasattr(agenda_carregar, 'carregar_contatos'):
            agenda_carregar.carregar_contatos(self.filename)
        else:
            agenda_carregar.carregar_json(self.filename)

        # Coleta dinâmica do contêiner interno do estudante
        contatos_carregados = []
        for attr in agenda_carregar.__dict__.values():
            if isinstance(attr, list):
                contatos_carregados = attr
                break

        total_divergentes = 0
        if len(contatos_carregados) != volume:
            total_divergentes = abs(len(contatos_carregados) - volume)
        else:
            for c in contatos_carregados:
                if c.nome in esperados:
                    exp_tel, exp_email = esperados[c.nome]
                    if str(c.telefone) != exp_tel or c.email != exp_email:
                        total_divergentes += 1
                else:
                    total_divergentes += 1

        if total_divergentes > 0:
            pct = (total_divergentes / volume) * 100
            self.fail(f"Erro de processamento sequencial TXT na Agenda: {pct:.2f}% de falha")

if __name__ == "__main__":
    executar_testes(TestAgendaContatos)