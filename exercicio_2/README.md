# Exercício 2: Controle de Estoque de Produtos

Uma loja de ferragens perdeu o seu banco de dados e agora precisa controlar o estoque na unha. Como nomes de produtos frequentemente contêm vírgulas (ex: "Parafuso, Tipo A"), salvar usando vírgulas quebra o sistema. 

O objetivo é serializar e desserializar uma lista de objetos `Produto` num arquivo TXT. Como nomes de produtos podem conter espaços ou vírgulas, use o ponto e vírgula (`;`) como separador.

### Estrutura Esperada

**Classe `Produto`**
* `__init__(self, id, nome, preco, quantidade)`

**Classe `Estoque`**
* `__init__(self)`: Inicia a lista de produtos vazia.
* `adicionar_produto(self, produto)`
* `salvar_estoque(self, filename)`: Grava os produtos separados por `;`.
* `carregar_estoque(self, filename)`: Lê as linhas, separa os dados e recria os objetos na memória.

**Exemplo de Arquivo Gerado (`estoque.txt`):**
```text
ID_01;Parafuso, Tipo A;1.50;500
ID_02;Martelo;25.99;30
