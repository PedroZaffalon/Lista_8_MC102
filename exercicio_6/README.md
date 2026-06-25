# Exercício 6: Controle de Biblioteca Relacional

A Biblioteca Municipal quer modernizar o sistema de empréstimos. Eles têm uma lista de livros e uma lista de usuários. Como dizer que um usuário pegou 3 livros específicos?

No arquivo do usuário, salvaremos os IDs de usuários (`U-XX`) e dos livros (`L-XX`) que ele pegou separados por um caractere especial (um `|`). Ao carregar o sistema, você precisará ler esse campo, separar os IDs e reestabelecer o vínculo dos objetos na memória.

Arquivos de texto só guardam texto puro, eles não entendem o que é um objeto Python. Por isso, quando salvamos, guardamos apenas o ID do livro na linha do usuário (ex: `L-01|L-45`).

Na hora de **carregar os dados (reestabelecer o vínculo)**, o seu código deve seguir obrigatoriamente estes **3 passos**:

1. **Carregar os livros primeiro:** Você precisa ler o arquivo `livros.txt` antes de tudo. Guarde todos os objetos `Livro` criados dentro de um dicionário na sua classe principal (ex: `self.livros = {"L-01": objeto_livro_1, "L-02": objeto_livro_2}`).
2. **Ler os IDs guardados:** Quando for ler o arquivo `usuarios.txt`, você vai encontrar o campo de livros emprestados como uma string (ex: `"L-01|L-45"`). Use o `.split("|")` para transformar isso em uma lista de strings: `["L-01", "L-45"]`.
3. **Fazer a busca e conectar:** Para cada ID dessa lista, vá até o seu dicionário de livros (`self.livros.get(id)`) para capturar o **objeto real** que está lá guardado e adicione-o na lista `livros_emprestados` do usuário.

### Estrutura Esperada

**Classe `Livro` e `Usuario`**
* `Livro.__init__(self, id, titulo, autor, disponivel=True)`
* `Usuario.__init__(self, id, nome)`: Inicie uma lista interna de `livros_emprestados` vazia.

**Classe `SistemaBiblioteca`**
* `cadastrar_livro(self, livro)` e `cadastrar_usuario(self, usuario)`
* `obter_livro(self, id_livro)` e `obter_usuario(self, id_u)`
* `realizar_emprestimo(self, id_usuario, id_livro)`
* `salvar_dados(self, arq_livros, arq_usuarios)`: No TXT de usuários, junte os IDs com `|`.
* `carregar_dados(self, arq_livros, arq_usuarios)`: Reconstrua as conexões.

**Exemplo (`livros.txt`):**
```text
L-01;O Hobbit;J.R.R. Tolkien;False
L-02;1984;George Orwell;True
```

**Exemplo (`usuarios.txt`):**
```text
U-99;Ana Beatriz;L-01|L-45
U-100;Carlos;