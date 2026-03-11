"""
Document Management MCP Server

This server provides access to documents in the documents/ folder
and provides tools for reading, editing, and formatting them.

Original implementation using FastMCP framework.
Note: This version may have compatibility issues with Python 3.13.
For a working alternative, see simple_mcp_server.py
"""

import os
import json
from pathlib import Path
from typing import Dict, List, Any

from mcp.server.fastmcp import FastMCP
from pydantic import Field
from mcp.server.fastmcp.prompts import base


# Document storage
documents: Dict[str, str] = {}

def load_documents() -> None:
    """Carrega documentos da pasta documents/"""
    documents_dir = Path("documents")
    
    if not documents_dir.exists():
        print("📂 Pasta 'documents' não encontrada. Criando...")
        documents_dir.mkdir()
        return
    
    supported_extensions = ['.txt', '.md', '.json', '.csv']
    
    for file_path in documents_dir.iterdir():
        if file_path.is_file() and file_path.suffix.lower() in supported_extensions:
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    documents[file_path.name] = content
                    print(f"✅ Carregado: {file_path.name}")
            except Exception as e:
                print(f"❌ Erro ao carregar {file_path.name}: {e}")
    
    print(f"📄 Total de documentos: {len(documents)}")

def save_document(filename: str, content: str) -> None:
    """Salva documento na pasta documents/"""
    file_path = Path("documents") / filename
    try:
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        documents[filename] = content
        print(f"💾 Salvo: {filename}")
    except Exception as e:
        print(f"❌ Erro ao salvar {filename}: {e}")
        raise

# Carregar documentos na inicialização
load_documents()

# Create the MCP server
mcp = FastMCP("DocumentManager")

# Resources (para leitura pura)
@mcp.resource("documents://list")
def list_documents_resource() -> str:
    """Lista todos os documentos disponíveis como resource"""
    return json.dumps({
        "documents": list(documents.keys()),
        "total": len(documents)
    })

@mcp.resource("documents://{filename}")
def read_document_resource(filename: str) -> str:
    """Lê o conteúdo de um documento como resource"""
    if filename not in documents:
        available = ", ".join(documents.keys())
        raise ValueError(f"Documento '{filename}' não encontrado. Disponíveis: {available}")
    
    return documents[filename]

# Tools (para operações que modificam estado ou processam dados)

@mcp.tool()
def edit_document(filename: str, content: str) -> str:
    """
    Edita ou cria um documento
    
    Args:
        filename: Nome do arquivo
        content: Novo conteúdo do arquivo
    """
    save_document(filename, content)
    return f"Documento '{filename}' foi editado com sucesso"

@mcp.tool()
def search_documents(query: str) -> Dict[str, List[str]]:
    """
    Busca por texto nos documentos
    
    Args:
        query: Texto a ser procurado
    """
    results = {}
    query_lower = query.lower()
    
    for filename, content in documents.items():
        lines = content.split('\n')
        matching_lines = []
        
        for i, line in enumerate(lines, 1):
            if query_lower in line.lower():
                matching_lines.append(f"Linha {i}: {line.strip()}")
        
        if matching_lines:
            results[filename] = matching_lines
    
    return results

@mcp.tool()
def reload_documents() -> str:
    """Recarrega todos os documentos da pasta documents/"""
    documents.clear()
    load_documents()
    return f"Documentos recarregados. Total: {len(documents)}"

@mcp.prompt(
    name="format",
    description="Formata documentos em mardown"
)
def format_document(
    doc_id: str = Field(description="ID do documento a ser formatado")
) -> list[base.Message]:
    prompt = f"""
Your goal is to reformat a document to be written with markdown syntax.

The id of the document you need to reformat is:
<document_id>
{doc_id}
</document_id>

Add in headers, bullet points, tables, etc as necessary. Feel free to add in structure.
Use the 'edit_document' tool to edit the document. After the document has been reformatted...
"""
    return [base.UserMessage(prompt)]
    

if __name__ == "__main__":
    # Run the server
    mcp.run(transport="stdio")
