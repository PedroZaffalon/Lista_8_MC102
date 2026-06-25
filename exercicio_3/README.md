# Exercício 3: Sistema de Conta Bancária com Logs

O Banco Central exige auditoria rigorosa. Se o sistema bancário travar no meio do dia, o banco precisa saber exatamente tudo o que aconteceu até o milissegundo do travamento, além de manter o saldo final das contas.

Toda vez que um depósito ou saque ocorrer, o sistema deve gravar imediatamente a ação no arquivo de log. Paralelamente, o sistema pode salvar uma "foto" do saldo atual das contas em outro arquivo.

### Estrutura Esperada

**Classe `ContaBancaria`**
* `__init__(self, titular, saldo=0.0)`
* `depositar(self, valor)`: Aumenta o saldo e grava a transação no `.log`.
* `sacar(self, valor)`: Diminui o saldo e grava no `.log` (bloqueie saldo negativo).

**Classe `GerenciadorContas`**
* `__init__(self)`
* `adicionar_conta(self, conta)`
* `obter_conta(self, titular)`
* `salvar_contas(self, caminho)`: Salva no formato `Titular;Saldo`.
* `carregar_contas(self, caminho)`: Lê o `.txt` e reconstrói as contas.

**Exemplo de Histórico (`transacoes.log`):**
```text
João: DEPÓSITO de 100.00 | Saldo Atual: 100.00
João: SAQUE de 20.00 | Saldo Atual: 80.00
```

**Exemplo de Estado Consolidado (`contas.txt`):**
```text
João;80.00
Maria;5000.00