# Setup Instructions

Este projeto suporta tanto `pip` tradicional quanto `uv` para gerenciamento de dependências.

## Opção 1: Usando UV (Recomendado)

```bash
# Instalar uv se não tiver
curl -LsSf https://astral.sh/uv/install.sh | sh

# Sincronizar dependências (cria .venv automaticamente)
uv sync

# Ativar ambiente virtual
source .venv/bin/activate

# Executar o projeto
python main.py
```

## Opção 2: Usando pip tradicional

```bash
# Criar ambiente virtual com Python 3.11
/opt/homebrew/bin/python3.11 -m venv .venv

# Ativar ambiente virtual
source .venv/bin/activate

# Instalar dependências
pip install -e .

# Executar o projeto
python main.py
```

## Comandos disponíveis

- `python main.py` - Cliente CLI interativo
- `mcp dev mcp_server.py` - Servidor MCP de documentos
- `uv run mcp_client.py` - Cliente MCP básico

## Desenvolvimeto com uv

```bash
# Adicionar nova dependência
uv add <pacote>

# Adicionar dependência de desenvolvimento  
uv add --dev <pacote>

# Executar comandos no ambiente virtual
uv run python main.py

# Instalar dependências de desenvolvimento
uv sync --dev
```
