# Exercício 1: Gerenciador de Notas de Alunos

A escola "Nova Era" precisa de um sistema rápido para registrar as notas dos alunos diretamente no terminal. Como o sistema roda em computadores antigos, eles precisam que tudo seja salvo em um arquivo de texto simples (`.txt`).

Toda vez que um aluno for salvo, o sistema não pode apagar os dados anteriores. Você deve usar o modo de anexação (*append*) para adicionar a nova linha no final do arquivo. Depois, crie uma função que leia esse arquivo linha a linha, calcule a média na hora e retorne apenas quem passou de ano (média >= 7.0).

### Estrutura Esperada

**Classe `Aluno`**
* `__init__(self, nome, nota1, nota2)`: Converte as notas para *float*.
* `calcular_media(self)`: Retorna a média aritmética.

**Funções do Arquivo (Fora da classe)**
* `salvar_aluno(aluno, filename)`: Salva no formato `Nome,Nota1,Nota2` (adicionando ao final do arquivo).
* `listar_aprovados(filename)`: Lê o arquivo e retorna uma lista de strings com os nomes dos aprovados.

**Exemplo de Arquivo Gerado (`alunos.txt`):**
```text
João Silva,8.5,9.0
Maria Souza,5.0,6.5