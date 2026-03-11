# 🤖 MCP Chat - Intelligent CLI Assistant

[![Python](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![MCP](https://img.shields.io/badge/MCP-Compatible-green.svg)](https://modelcontextprotocol.io/)
[![Claude](https://img.shields.io/badge/Claude-Sonnet%203.5-orange.svg)](https://www.anthropic.com/)
[![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

> **Um assistente de chat em linha de comandos que conecta Claude com seus documentos locais usando o Model Context Protocol (MCP)**

## ✨ O que este projeto faz?

Imagine ter um assistente IA que pode:
- 📖 **Ler seus documentos** automaticamente
- 💬 **Conversar sobre eles** de forma natural
- ✏️ **Editá-los** conforme necessário
- 🔍 **Procurar informações** específicas

Tudo isso **direto do terminal**, usando a tecnologia mais avançada de IA conversacional!

## 🎯 Para quem é este projeto?

- **Desenvolvedores** que querem aprender sobre MCP
- **Estudantes** interessados em integração IA + documentos  
- **Profissionais** que precisam processar documentos com IA
- **Entusiastas** de tecnologia e automação

## ✨ Melhorias e modificações implementadas

Este projeto foi **aprimorado** com funcionalidades específicas para tornar o uso mais prático e eficiente:

### 🗂️ **Sistema de documentos em pasta**
- ✅ **Leitura automática** de documentos da pasta `documents/`
- ✅ **Detecção inteligente** de novos arquivos adicionados
- ✅ **Organização simples** - apenas copie seus arquivos para a pasta

### 📝 **Funcionalidades avançadas de texto**
- ✅ **Busca contextual** dentro dos documentos
- ✅ **Edição inteligente** com preservação de formatação
- ✅ **Processamento de múltiplos formatos** (.txt, .md, .csv, .json)
- ✅ **Recarregamento dinâmico** para capturar mudanças

### ⚡ **Arquitetura MCP otimizada**
- ✅ **Arquitetura híbrida** - Resources para leitura + Tools para ações
- ✅ **Performance melhorada** - Cache automático para operações de leitura
- ✅ **Semântica correta** - Separação clara entre dados e operações

> 💡 **Diferencial:** Estas modificações tornam o sistema mais **prático** para uso diário, permitindo que você trabalhe naturalmente com seus documentos locais.

## 🚀 Começe em 5 minutos

### 1️⃣ **Pré-requisitos**
- Python 3.10+ instalado (python 3.11 utlizado)
- Chave API da Anthropic ([obtenha aqui - grátis para começar](https://console.anthropic.com))

### 2️⃣ **Instalação**
```bash
# Clone o repositório
git clone https://github.com/seu-usuario/mcp-chat.git
cd mcp-chat

# Configure o ambiente Python
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate   # Windows

# Instale as dependências
pip install -e .
```

### 3️⃣ **Configuração**
```bash
# Crie arquivo de configuração
echo "ANTHROPIC_API_KEY=sua-chave-aqui" > .env

# Crie pasta para documentos (opcional)
mkdir documents
echo "# Teste\nEste é um documento de exemplo." > documents/exemplo.md
```

### 4️⃣ **Primeiro uso**
```bash
# Inicie o chat!
python main.py
```

## 💡 Como usar

### 💬 **Comandos de exemplo**
Depois de iniciar com `python main.py`, experimente:

```
Usuário: Olá! Que documentos você pode ver?
Claude: Vou checar os documentos disponíveis para você...

Usuário: Leia o arquivo exemplo.md
Claude: Claro! Vou ler o conteúdo do arquivo exemplo.md...

Usuário: Procure por "teste" nos documentos
Claude: Procurando por "teste" em todos os documentos...

Usuário: Crie um novo arquivo chamado "notas.md" com uma lista de tarefas
Claude: Vou criar o arquivo notas.md com uma lista de tarefas para você...
```

## 🛠️ Como funciona?

### **Model Context Protocol (MCP)**

O MCP é uma tecnologia que permite que LLMs como Claude se conectem com sistemas externos de forma segura. Este projeto implementa:

- 🗄️ **Servidor MCP** - Gerencia documentos locais
- 🔌 **Cliente MCP** - Conecta Claude ao servidor  
- 💻 **Interface CLI** - Sua janela para o sistema

### **Tools e Resources disponíveis**

> 🎯 **Arquitetura híbrida otimizada:** Usa **Resources** para leitura eficiente e **Tools** para operações que modificam dados

**📄 Resources (acesso rápido):**
- `documents://list` - Lista todos os documentos (JSON estruturado)
- `documents://{filename}` - Acesso direto ao conteúdo dos arquivos
  -  **Detecção automática de MIME type** - FastMCP identifica automaticamente:
    - `.md` → `text/markdown`
    - `.json` → `application/json`
    - `.csv` → `text/csv`
    - `.txt` → `text/plain`

**🛠️ Tools (operações ativas):**
- ✏️ `edit_document` - Cria ou edita documentos com preservação de formato
- 🔍 `search_documents` - Busca inteligente por texto nos documentos
- 🔄 `reload_documents` - Recarrega automaticamente novos arquivos adicionados

**📋 Prompts (automação inteligente):**
- 🎨 `format` - Converte qualquer documento para Markdown estruturado

### **🎯 Entendendo: Prompts vs Resources vs Tools**

O MCP define 3 tipos diferentes de funcionalidades:

| Tipo | Propósito | Quando usar | Exemplo no projeto |
|------|-----------|-------------|-------------------|
| **Resources** | 📖 **Acesso a dados** | Leitura rápida, cache automático | `documents://list` - lista arquivos |
| **Tools** | 🔧 **Ações que modificam** | Operações, transformações, side-effects | `edit_document` - modificar arquivo |
| **Prompts** | 🤖 **Automação guiada** | Workflows complexos executados pela IA | `format` - conversão inteligente |

**💡 Por que essa separação?**
- **Resources**: Otimizados para performance e cache
- **Tools**: Controlam efeitos colaterais de forma segura  
- **Prompts**: Permitem automação inteligente delegada à IA

### **Formatos suportados**
`.txt` • `.md` • `.csv` • `.json` • `.xml` • `.yaml`

## 📁 Estrutura do projeto

```
mcp-chat/
├── 🚀 main.py              # Entrada principal
├── 🔌 mcp_client.py        # Cliente MCP 
├── 🗄️ mcp_server.py        # Servidor MCP
├── 📦 core/                # Módulos principais
│   ├── 💬 chat.py          # Lógica do chat
│   ├── 🤖 claude.py        # API do Claude
│   ├── 🖥️ cli_chat.py      # Interface CLI
│   └── 🔧 tools.py         # Ferramentas
├── 📁 documents/           # Seus documentos
├── 🔐 .env                 # Configurações sensíveis (API keys)
└── ⚙️ pyproject.toml       # Configurações
```

## 🎓 Aspectos educacionais

Este projeto é ideal para aprender sobre:

### **🔗 Integração IA-Sistema**
- Como conectar LLMs com dados locais
- Padrões de comunicação IA ↔ Software
- Segurança em integrações IA

### **🛠️ Desenvolvimento com IA**
- APIs modernas (Claude, OpenAI)
- Protocolos de comunicação (JSON-RPC)
- Arquitetura cliente-servidor

### **� Gerenciamento de arquivos com IA**
- **Sistema de pasta inteligente** - Como estruturar dados para IA
- **Processamento de texto avançado** - Técnicas de busca e edição
- **Detecção automática de formatos** - MIME type automático baseado em extensão
- **Recarregamento dinâmico** - Padrões de observação de arquivos
- **Cache inteligente** - Resources otimizados para performance

### **�🚀 Tecnologias modernas**
- **FastMCP** - Framework para servidores MCP
- **Poetry/pyproject.toml** - Gerenciamento de dependências moderno  
- **Async Python** - Programação assíncrona
- **CLI Tools** - Interfaces de linha de comando profissionais

## 🔧 Personalização e extensão

### **🎨 Adicionar novos formatos**
```python
# Em mcp_server.py, linha ~20
supported_extensions = ['.txt', '.md', '.csv', '.json', '.py', '.yaml']
```

### **🛠️ Criar novas ferramentas**
```python
# Exemplo de nova ferramenta
@mcp.tool()
def count_words(file_path: str) -> str:
    """Conta palavras em um documento"""
    # Sua lógica aqui
    return f"Documento tem X palavras"
```

### **🎯 Customizar comportamento do Claude**
```python
# Em core/claude.py, modificar system_prompt
system_prompt = "Você é um assistente especializado em..."
```

## 🚨 Problemas comuns

<details>
<summary><strong>❌ "ModuleNotFoundError" ou import errors</strong></summary>

```bash
# Solução
pip install -e .
# ou
pip install -r requirements.txt
```
</details>

<details>
<summary><strong>❌ "Server not responding"</strong></summary>

```bash
# Teste isolado primeiro
python test_mcp_server.py

# Limpe o cache se necessário
find . -name "__pycache__" -exec rm -rf {} +
```
</details>

<details>
<summary><strong>❌ Problemas com Python 3.13</strong></summary>

```bash
# Use Python 3.11 (mais estável)
pyenv install 3.11.9
pyenv local 3.11.9
```
</details>

<details>
<summary><strong>❌ "uv command not found"</strong></summary>

```bash
# Instale uv
pip install uv
```
</details>

## 📚 Recursos e aprendizado

### **📖 Documentação oficial**
- [Model Context Protocol](https://modelcontextprotocol.io/) - Especificação oficial
- [FastMCP](https://fastmcp.dev/) - Framework usado neste projeto  
- [Claude API](https://docs.anthropic.com/) - Documentação da API

### **🎯 Próximos passos para aprender**
1. **Modifique as ferramentas** - Adicione funcionalidades
2. **Explore outros LLMs** - Teste com OpenAI ou outros modelos
3. **Integre APIs externas** - Conecte com serviços web
4. **Crie interfaces gráficas** - Transforme em app web ou desktop

## 🤝 Contribuindo

Encontrou um bug? Tem uma ideia? Contribuições são bem-vindas!

1. **Fork** o projeto
2. **Crie uma branch** para sua feature  
3. **Commit** suas mudanças
4. **Abra um Pull Request**

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo [LICENSE](LICENSE) para detalhes.

---

## 🙏 Agradecimentos

- **Anthropic** - Por criar o MCP e disponibilizar Claude
- **FastMCP** - Pela excelente framework que simplifica tudo
- **Comunidade Python** - Por todas as bibliotecas incríveis

---

<div align="center">

### ⭐ Se este projeto te ajudou, considere dar uma estrela!

**Made with ❤️ and 🤖**

[🔗 Documentação](https://modelcontextprotocol.io/) • [🐛 Issues](../../issues) • [💬 Discussões](../../discussions)

