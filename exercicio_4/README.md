# Exercício 4: Gerenciador de Tarefas com Prioridades

Você está desenvolvendo um aplicativo de produtividade. O usuário precisa fechar o app, abrir no dia seguinte e ver suas tarefas exatamente como as deixou.

Tome cuidado com valores **Booleanos**. Arquivos de texto só guardam texto. Quando você salva `True` num TXT, ele vira a palavra `"True"`. Ao carregar, o Python lerá a string `"True"` (que não é um booleano). Você terá que tratar isso manualmente para recriar o objeto de forma correta.

### Estrutura Esperada

**Classe `Tarefa`**
* `__init__(self, titulo, descricao, prioridade, concluida=False)`

**Classe `ListaTarefas`**
* `__init__(self)`
* `adicionar(self, tarefa)`
* `concluir(self, titulo)`: Busca pelo título e marca `concluida` como True.
* `obter_tarefa(self, titulo)`
* `salvar(self, filename)`: Formato `Titulo;Descricao;Prioridade;Concluida`.
* `carregar(self, filename)`: Lembrar de converter a string `"True"` de volta para booleano `True`.

**Exemplo (`tarefas.txt`):**
```text
Estudar Python;Revisar POO;Alta;True
Comprar pão;Padaria da esquina;Baixa;False