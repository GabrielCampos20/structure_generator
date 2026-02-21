# Structure Generator

Script em Python para gerar a estrutura de pastas e arquivos de um diretório no formato de árvore, salvando o resultado em um arquivo de texto.

## Como funciona

O script percorre recursivamente um diretório raiz e monta uma visualização em árvore, com:

- Diretórios aparecendo antes de arquivos
- Itens ordenados alfabeticamente
- Sufixo `/` para identificar diretórios
- Filtro de arquivos ocultos e temporários
- Lista de diretórios/itens ignorados
- Controle de profundidade máxima da recursão

Ao final, ele salva a saída em um arquivo (por padrão, `estrutura.txt`).

## Requisitos

- Python 3.8+ (ou compatível com `argparse` e `os` da biblioteca padrão)

## Uso

Uso mais comum (passando o caminho da pasta raiz que você quer mapear):

```bash
python gerador_estrutura.py /home/user/projetos/meu_projeto/frontend
```

No formato geral:

```bash
python gerador_estrutura.py <diretorio_raiz> [opções]
```

### Argumentos

- `root_dir` (obrigatório): diretório raiz para gerar a estrutura
- `-o`, `--output`: arquivo de saída (padrão: `estrutura.txt`)
- `-i`, `--ignore`: itens adicionais para ignorar (separados por espaço)
- `-d`, `--depth`: profundidade máxima de recursão (padrão: `6`)

## Exemplo

```bash
python gerador_estrutura.py /home/user/projetos/meu_projeto/frontend -o estrutura_frontend.txt
```

Com opções adicionais:

```bash
python gerador_estrutura.py /home/user/projetos/meu_projeto/frontend -o minha_estrutura.txt -i .idea coverage -d 4
```

## Itens ignorados por padrão

O script já ignora automaticamente:

- `node_modules`, `.git`, `.vscode`, `__pycache__`
- `vendor`, `dist`, `build`, `target`, `bin`, `obj`
- `package-lock.json`, `yarn.lock`, `.DS_Store`

Além disso, também ignora:

- Arquivos/pastas ocultos (prefixo `.`)
- Arquivos temporários terminados em `~` e `.tmp`

## Exemplo de saída

```text
meu_projeto/
├── src/
│   ├── app.py
│   └── utils/
│       └── helpers.py
└── README.md
```

## Mensagens do script

Ao concluir a execução, o script informa:

- Caminho absoluto do arquivo gerado
- Lista final de itens ignorados

Se o diretório raiz não existir, ele exibe erro e encerra com código de saída `1`.