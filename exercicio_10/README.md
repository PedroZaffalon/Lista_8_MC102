# Exercício 10: Urna Eletrônica com Auditoria e Ranking

A comissão eleitoral contratou você para fazer o sistema de uma urna eletrônica de bairro. Por segurança, se faltar luz no meio da votação, nenhum voto pode ser perdido.

Cada voto deve acionar uma escrita instantânea no arquivo de texto (`append`). Quando a eleição acaba, o mesário clica em "Finalizar" e o sistema deve ler os dados, somar, **ordenar do maior para o menor** e cuspir um `.txt` final com o pódio.

### Estrutura Esperada

**Classe `Candidato`**
* `__init__(self, numero, nome, votos=0)`

**Classe `UrnaEletronica`**
* `__init__(self, arquivo_auditoria="auditoria.txt")`
* `cadastrar_candidato(self, candidato)`: Guarda o candidato em um dicionário interno usando o número como chave.
* `votar(self, numero)`: Append imediato no TXT de auditoria.
* `gerar_resultado_txt(self, arq_saida)`: Gera o ranking final no arquivo de texto.

**Exemplo do Arquivo Temporário Contínuo (`auditoria.txt`):**
```text
Voto computado para: 10
Voto computado para: 10
Voto computado para: 20
Voto computado para: 10
```

**Exemplo (`resultado.txt`):**
```text
10;Candidato 10;3
20;Candidato Direita;1