# Desafio MBA Engenharia de Software com IA - Full Cycle

## 📋 Sobre o Projeto

Este projeto implementa um sistema de **RAG (Retrieval-Augmented Generation)** que permite fazer perguntas sobre documentos PDF usando inteligência artificial. O sistema utiliza busca vetorial para encontrar informações relevantes nos documentos e uma LLM (Large Language Model) para gerar respostas baseadas exclusivamente no contexto encontrado.

### Funcionalidades

- **Ingestão de PDFs**: Processa documentos PDF, divide em chunks e armazena embeddings vetoriais
- **Busca Semântica**: Encontra trechos relevantes dos documentos usando busca por similaridade vetorial
- **Chat com Contexto**: Responde perguntas baseadas apenas no conteúdo dos documentos, sem usar conhecimento externo

## 🏗️ Arquitetura

O projeto é composto por três módulos principais:

1. **`ingest.py`**: Responsável pela ingestão e processamento de documentos PDF
2. **`search.py`**: Realiza busca vetorial e formata prompts com contexto
3. **`chat.py`**: Interface de chat interativa que combina busca e geração de respostas

### Tecnologias Utilizadas

- **LangChain**: Framework para construção de aplicações com LLMs
- **OpenAI**: Para geração de embeddings e respostas (GPT-4o-mini)
- **PostgreSQL + pgvector**: Banco de dados vetorial para armazenamento e busca
- **Docker Compose**: Orquestração da infraestrutura

## 🚀 Como Executar

### Pré-requisitos

- Docker e Docker Compose instalados
- Python 3.8+ (se executar localmente)
- Chave de API da OpenAI

### Passo 1: Configurar Variáveis de Ambiente

Crie um arquivo `.env` na raiz do projeto com as seguintes variáveis:

```env
OPENAI_API_KEY=sua_chave_aqui
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/rag
PG_VECTOR_COLLECTION_NAME=nome_da_colecao
PDF_PATH=caminho/para/seu/documento.pdf
OPENAI_EMBEDDING_MODEL=text-embedding-3-small
OPENAI_MODEL=text-embedding-3-small
```

### Passo 2: Iniciar a Infraestrutura

Inicie o PostgreSQL com pgvector usando Docker Compose:

```bash
docker-compose up -d
```

Aguarde alguns segundos para o banco de dados estar pronto e a extensão pgvector ser instalada.

### Passo 3: Instalar Dependências

```bash
pip install -r requirements.txt
```

### Passo 4: Ingerir Documentos

Execute o script de ingestão para processar o PDF e armazenar os embeddings:

```bash
python src/ingest.py
```

Este script irá:
- Carregar o PDF especificado em `PDF_PATH`
- Dividir o documento em chunks de 1000 caracteres com sobreposição de 150 caracteres
- Gerar embeddings usando o modelo da OpenAI
- Armazenar os chunks e embeddings no PostgreSQL

### Passo 5: Fazer Perguntas

Execute o script de chat para interagir com os documentos:

```bash
python src/chat.py
```

Digite sua pergunta quando solicitado. O sistema irá:
1. Buscar os trechos mais relevantes do documento usando busca vetorial
2. Formatar um prompt com o contexto encontrado
3. Gerar uma resposta usando GPT-4o-mini baseada apenas no contexto

## 📝 Como Funciona

### Fluxo de Ingestão

1. O PDF é carregado e dividido em chunks menores
2. Cada chunk recebe um embedding vetorial gerado pela OpenAI
3. Os chunks e embeddings são armazenados no PostgreSQL com pgvector

### Fluxo de Busca e Resposta

1. A pergunta do usuário é convertida em um embedding
2. O sistema busca os 10 chunks mais similares usando busca por similaridade vetorial
3. Um prompt é formatado com o contexto encontrado e regras estritas:
   - Responder apenas com base no contexto
   - Se a informação não estiver no contexto, informar que não há informações suficientes
   - Nunca inventar ou usar conhecimento externo
4. A LLM gera uma resposta baseada exclusivamente no contexto fornecido

## 🔧 Estrutura do Projeto

```
.
├── docker-compose.yml      # Configuração do PostgreSQL com pgvector
├── requirements.txt        # Dependências Python
├── .env.example           # Exemplo de variáveis de ambiente
├── document.pdf           # Documento de exemplo
└── src/
    ├── ingest.py          # Script de ingestão de documentos
    ├── search.py          # Módulo de busca vetorial
    └── chat.py            # Interface de chat interativa
```

## ⚙️ Configurações Avançadas

### Modelos de Embedding

Você pode alterar o modelo de embedding modificando a variável `OPENAI_EMBEDDING_MODEL` no `.env`. Modelos disponíveis:
- `text-embedding-3-small` (padrão, mais rápido e econômico)
- `text-embedding-3-large` (mais preciso, mais caro)

### Tamanho dos Chunks

No arquivo `ingest.py`, você pode ajustar os parâmetros de divisão:
- `chunk_size`: Tamanho dos chunks (padrão: 1000)
- `chunk_overlap`: Sobreposição entre chunks (padrão: 150)

### Número de Resultados

No arquivo `search.py`, altere o parâmetro `k` na função `similarity_search_with_score` para buscar mais ou menos chunks (padrão: 10).

## 🛑 Parar a Infraestrutura

Para parar o PostgreSQL:

```bash
docker-compose down
```

Para remover também os volumes (apagando os dados):

```bash
docker-compose down -v
```

## 📚 Observações

- O sistema foi projetado para responder **apenas** com base no conteúdo dos documentos ingeridos
- Se uma pergunta não puder ser respondida com o contexto disponível, o sistema informará isso claramente
- A ingestão precisa ser executada novamente sempre que novos documentos forem adicionados ou quando o banco de dados for recriado