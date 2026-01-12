# Randomizador de Prefixos de Ficheiros

Este é um script simples em Python desenhado para mudar aleatoriamente os prefixos numéricos de ficheiros num diretório específico. É ideal para alterar a ordem de reprodução de listas, documentos ou apresentações que dependam de uma ordenação numérica no nome.

## Introdução

O objetivo deste projeto é renomear ficheiros contidos na pasta `/files`, trocando os números iniciais entre si de forma aleatória, mas mantendo o resto do nome do ficheiro intacto.

**Exemplo prático:**
Se tiveres `01-track.mp3` e `02-intro.mp3`, o script pode transformá-los em `02-track.mp3` e `01-intro.mp3`.


## Manual de Instalação

Como este projeto utiliza apenas a biblioteca padrão do Python, a instalação é muito simples.

### Pré-requisitos

* **Python 3.x** instalado no teu computador.

### Passo a passo

1. **Baixar o código:**
Coloca o ficheiro `main.py` numa pasta à tua escolha.
2. **Estrutura de pastas:**
O script procura por uma pasta chamada `files` no mesmo local onde está o script. A tua estrutura deve ficar assim:
```text
minha_pasta_projeto/
├── main.py
└── files/
    ├── 01-documento_a.txt
    ├── 02-documento_b.pdf
    └── ...

```

## Manual de Utilização

Para que o script funcione corretamente, é necessário seguir uma regra simples de nomenclatura.

### 1. Preparar os ficheiros

Coloca os ficheiros que queres renomear dentro da pasta `files`.
**Regra Importante:** O nome de cada ficheiro **tem de começar obrigatoriamente por dois dígitos**.

* ✅ `01-musica.mp3` (Funciona)
* ✅ `99_fotos.jpg` (Funciona)
* ❌ `1-musica.mp3` (Não funciona - apenas 1 dígito)
* ❌ `notas_01.txt` (Não funciona - não começa por números)

### 2. Executar o script

Abre o terminal na pasta do projeto e corre o seguinte comando:

```bash
python main.py

```

### 3. Verificar o resultado

O script irá listar os ficheiros encontrados, mostrar o "mapa" das mudanças (ex: `01-... -> 05-...`) e aplicar as alterações automaticamente.

---

## Manual de Desinstalação (Destilação)

Se já não precisas do script ou queres limpar o projeto do teu computador, o processo de "destilação" (remoção) é simples:

1. **Salvar os Ficheiros:** Verifica a pasta `/files` e move os teus documentos importantes para outro local (caso queiras guardá-los).
2. **Apagar o Script:** Remove o ficheiro `change_name.py`.
3. **Remover a Pasta:** Apaga a pasta `/files` se estiver vazia ou se já tiveres feito backup.

Não foram instaladas bibliotecas externas nem criadas chaves de registo no sistema, por isso, apagar os ficheiros é suficiente para remover completamente o projeto.

---

# Agradecimentos

Gostaria de agradecer ao meu amigo **João Abel** por ter proposto este mini projeto.