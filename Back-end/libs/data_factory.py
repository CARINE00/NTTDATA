from datetime import datetime
import uuid

def gerar_payload_book_valido():
    """Gera um payload válido para criação de book."""
    return {
        "id": 0,  # API normalmente ignora esse id e gera o próprio
        "title": "Livro de Automação " + str(uuid.uuid4())[:8],
        "description": "Book criado via teste automatizado",
        "pageCount": 250,
        "publishDate": datetime.utcnow().isoformat() + "Z"
    }

def gerar_payload_book_invalido_pagecount_negativo():
    """Payload inválido com pageCount negativo para testar validação."""
    data = gerar_payload_book_valido()
    data["pageCount"] = -10
    return data

def gerar_novo_titulo():
    """Gera um novo título para teste de atualização."""
    return "Titulo Atualizado " + str(uuid.uuid4())[:8]
