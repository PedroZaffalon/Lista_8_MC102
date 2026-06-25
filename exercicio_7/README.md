# Exercício 7: Agenda de Contatos

O usuário precisa salvar seus contatos telefônicos de forma permanente para não perdê-los ao reiniciar o computador.

### Estrutura Esperada

**Classe `Contato`**
* `__init__(self, nome, telefone, email)`

**Classe `Agenda`**
* `__init__(self)`
* `adicionar_contato(self, contato)`
* `salvar_contatos(self, filename)`: Formato `Nome;Telefone;Email`.
* `carregar_contatos(self, filename)`

**Exemplo (`agenda.txt`):**
```text
Contato_0;912345678;c0@mail.com
Contato_1;987654321;c1@mail.com