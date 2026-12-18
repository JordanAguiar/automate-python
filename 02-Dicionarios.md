# Listas e Dicionários

Automação quase sempre trabalha com coleções: lista de arquivos, de servidores, de usuários.

- A lista guarda itens em **ORDEM**, você acessa por posição (servidores[0] é o primeiro), adiciona com _.append()_, conta com _len()_ e testa presença com _in_.
  - Servidores: ['web','db','cache']
- O dicionário guarda pares chave &rarr; valor, como uma ficha, é a estrutura perfeita para representar um item de inventário e é exatamente o formato que as APIs devolvem em JSON:
  - {'nome':'web01', 'ip':'192:168:0:10', 'porta':22}

## Ponto-chave

- Lista: ordem importa, primeiro item é o índice 0
- .append() adiciona; len() conta; in testa presença
- Dicionário: ficha com chaves nomeadas, acesso por servidor['ip']
- Lista de dicionários = tabela de inventário na memória
