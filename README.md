# Lista de Exercícios 8: Classes e Arquivos

Este repositório contém 10 desafios focados em **Manipulação de Arquivos (TXT, CSV, JSON)** e **Classes** em Python, sendo necessário completar **6 exercícios** dentre os 10 para completar o laboratório.

---

## Como resolver os exercícios?

Para cada um dos 10 exercícios, você encontrará uma pasta correspondente. Siga o fluxo abaixo para resolver cada exercício:

### 1. Implemente as Classes
Dentro de cada pasta, há um arquivo de implementação principal (ex: `aluno.py`, `estoque.py`, `banco.py`). É **exclusivamente** nestes arquivos que você deve escrever o seu código. Desenvolva as classes, os métodos e a lógica de persistência conforme solicitado no enunciado.

### 2. Teste Manualmente
Antes de rodar a correção automática, crie os seus próprios testes. Você pode criar um arquivo temporário (ex: `rascunho.py`) ou usar o terminal interativo do Python para instanciar suas classes, salvar os arquivos e verificar se o TXT, CSV ou JSON foi gerado corretamente. 

### 3. Valide com o Corretor Automático
Quando achar que sua solução está pronta, execute o arquivo `main.py` de dentro da pasta do exercício. 

> **Atenção:** O `main.py` criará milhares de registros aleatórios para testar o seu código.

A saída do terminal usará o padrão do beecrowd:
* **`SUCCESS`**: Seu código funcionou perfeitamente.
* **`RUNTIME ERROR`**: Seu código quebrou, estourou a memória ou teve algum erro de sintaxe/exceção.
* **`WRONG ANSWER (% de erro)`**: Seu código rodou até o final, mas salvou ou leu os dados incorretamente, perdendo informações no processo. A porcentagem indicará a taxa de falha.

---

## Instruções de Entrega

Quando você tiver finalizado os exercícios, você deverá enviar o seu trabalho para a correção final.

**REGRA DE SUBMISSÃO:** Você deve compactar e enviar **APENAS OS 6 ARQUIVOS DE IMPLEMENTAÇÃO**. 

**NÃO envie:**
* Os arquivos `main.py` (testes).
* O arquivo `runner.py`.
* Os arquivos de texto, `.csv` ou `.json` gerados durante os seus testes.
* Pastas do repositório.

Crie um arquivo chamado `meu_nome_completo.zip` contendo estritamente os seguintes arquivos na raiz do zip:
1. `aluno.py`
2. `tarefas.py`
3. `catalogo.py`
4. `log_parser.py`
7. `rpg.py`
6. `urna.py`

Arquivos enviados fora desse formato ou contendo os scripts de teste resultarão em falha no sistema de correção.
