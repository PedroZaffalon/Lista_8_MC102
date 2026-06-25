# Exercício 5: Catálogo de Filmes e Séries (Polimorfismo)

Uma nova plataforma de streaming precisa de um catálogo. Filmes têm "duração", Séries têm "temporadas", mas ambos são mídias.

Como salvar dois objetos diferentes no mesmo arquivo de texto e saber qual é qual na hora de carregar? A solução é gravar uma "Etiqueta" (uma coluna identificadora) no início de cada linha. Na hora da leitura, o seu código deve olhar essa etiqueta e tomar a decisão de qual objeto instanciar.

### Estrutura Esperada

**Classe Mães e Filhas**
* `Midia`: `__init__(self, titulo, ano, genero)`
* `Filme(Midia)`: `__init__(self, titulo, ano, genero, duracao_minutos)`
* `Serie(Midia)`: `__init__(self, titulo, ano, genero, temporadas)`

**Classe `Catalogo`**
* `__init__(self)`
* `adicionar_midia(self, midia)`
* `salvar_catalogo(self, caminho)`: Grave a classe correspondente (FILME ou SERIE) no início.
* `carregar_catalogo(self, caminho)`: Use `if` na leitura para instanciar a classe certa.

**Exemplo (`catalogo.txt`):**
```text
FILME;Matrix;1999;Sci-Fi;136
SERIE;Breaking Bad;2008;Drama;5