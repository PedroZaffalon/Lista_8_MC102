# Exercício 9: Sistema de "Save Game" de um RPG

O seu estúdio de games indie está finalizando um RPG. Quando o jogador entra numa fogueira, o jogo precisa salvar a vida dele e tudo o que ele carrega na mochila (inventário).

### Estrutura Esperada

**Classe `Personagem`**
* `__init__(self, nome, classe_rpg, nivel, vida, inventario=None)`: Se inventário for Nulo, vira lista vazia.

**Funções do Arquivo**
* `salvar_jogo(personagem, filepath)`: O inventário fica no final, convertido numa string unida por vírgulas.
* `carregar_jogo(filepath)`: Faça o `.split(";")` e pegue a última posição. Nela, faça um novo `.split(",")` para recriar a mochila de itens.

**Exemplo (`save.txt`):**
```text
Arthas;Guerreiro;45;1200;Poção de Cura,Espada Larga,Mapa