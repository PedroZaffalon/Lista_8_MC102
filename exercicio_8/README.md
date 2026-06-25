# Exercício 8: Analisador de Logs de Servidor

O servidor web da sua empresa sofreu um ataque na madrugada e gerou 5 mil linhas de log num arquivo de texto. O diretor de TI quer um relatório limpo na mesa dele em 5 minutos contendo apenas as falhas graves.

Ler arquivos gerados por outras máquinas. Você terá que ler um `.log` não-estruturado, usar o separador certo (` - `) para quebrar cada linha e aplicar um filtro que salva em um novo arquivo apenas o que importa (linhas de ERROR e CRITICAL).

### Estrutura Esperada

**Classe `LogParser`**
* `__init__(self)`: Cria a estrutura de dados para guardar os alertas.
* `analisar_arquivo(self, arq_entrada)`: Quebra as linhas por ` - ` e extrai só quem tem "ERROR" ou "CRITICAL" na primeira posição.
* `gerar_relatorio(self, arq_saida)`: Cria o arquivo de saída formatado.

**Exemplo de Arquivo de Entrada Bruto (`server.log`):**
```text
INFO - 2026-06-24 14:32:01 - Conexão estabelecida com o IP 192.168.1.50
DEBUG - 2026-06-24 14:32:05 - Verificando integridade dos módulos
ERROR - 2026-06-24 14:33:12 - Falha ao tentar autenticar usuário 'admin'
INFO - 2026-06-24 14:35:00 - Limpeza de cache realizada com sucesso
CRITICAL - 2026-06-24 14:38:45 - Memória cheia: Falha crítica no componente de armazenamento
```

**Exemplo Gerado (`relatorio.txt`):**
```text
RELATÓRIO DE ALERTAS (2 encontrados)
------------------------------
[ERROR] Falha ao tentar autenticar usuário 'admin'
[CRITICAL] Memória cheia: Falha crítica no componente de armazenamento