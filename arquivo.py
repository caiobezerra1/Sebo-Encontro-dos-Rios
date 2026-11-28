# Importando as bibliotecas necessárias, como json, Path e os dados do arquivo dados.py
import json 
from pathlib import Path
from dados import livros, isbns_cadastrados

# Define o caminho do arquivo acervo.json
caminho_arquivo = Path(__file__).parent / "dados" / "acervo.json"

def carregar_livros():
    """Carrega os livros do arquivo acervo.json e 
    atualiza a lista de livros e o conjunto de ISBNs cadastrados."""
    livros.clear()
    isbns_cadastrados.clear()

    try:
        with open(caminho_arquivo, "r", encoding="utf-8") as arquivo:
            registros = json.load(arquivo)

        if not isinstance(registros, list):
            print("Erro: O arquivo acervo.json não contém uma lista de livros")
            return

    except FileNotFoundError:
        print("Erro: O arquivo não encontrado, iniciando com um acervo vazio.")
        return

    except json.JSONDecodeError:
        print("Erro: O arquivo acervo.json não contém um JSON válido.")
        return

    except OSError as erro:
        print(f"Erro ao ler o arquivo: {erro}")
        return

    #Atualiza a lista principal dos livros
    livros.extend(registros)

    #Atualiza o conjunto de ISBNs
    for livro in livros:
        if "isbn" in livro:
            isbns_cadastrados.add(livro["isbn"])
    print(f"{len(livros)} livros carregados com sucesso!")

def salvar_livros():
    """Salva os livros no arquivo acervo.json"""
    try:
        caminho_arquivo.parent.mkdir(parents=True, exist_ok=True)

        with open(caminho_arquivo, "w", encoding="utf-8") as arquivo:
            json.dump(livros, arquivo, ensure_ascii=False, indent=4)
        print("Acervo salvo com sucesso!")
    except (OSError, TypeError) as e:
        print(f"Erro ao salvar o acervo: {e}")