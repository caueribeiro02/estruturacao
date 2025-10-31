import json
import re

# Caminhos dos arquivos
entrada = "dados_limpo_formatado.json"
saida = "dados_estruturado.json"

# Função para extrair título, data e texto principal
def extrair_campos(texto):
    linhas = [l.strip() for l in texto.split('.') if l.strip()]  # quebra simples por ponto
    primeira_linha = linhas[0] if linhas else texto[:100]
    
    # Extrair título: geralmente as primeiras palavras em maiúsculas
    titulo_match = re.search(r'^[A-ZÁÉÍÓÚÂÊÔÃÕÇ0-9 ,.\'-]{10,}', texto)
    titulo = titulo_match.group(0).strip() if titulo_match else primeira_linha.strip()
    
    # Extrair data: qualquer menção de dia, mês e ano
    padrao_data = re.compile(
        r"\b\d{1,2}\s*(de)?\s*(janeiro|fevereiro|março|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro)\s*(de)?\s*\d{4}\b",
        re.IGNORECASE
    )
    data_match = padrao_data.search(texto)
    data = data_match.group(0) if data_match else ""
    
    # Texto principal: tudo o que sobrar
    texto_limpo = re.sub(r'\s+', ' ', texto)
    
    return titulo, data, texto_limpo.strip()

# Ler o arquivo limpo
with open(entrada, "r", encoding="utf-8") as f:
    dados = json.load(f)

# Estruturar o novo formato
dados_estruturados = []
for i, item in enumerate(dados, start=1):
    texto = item.get("textos", "")
    if texto:
        titulo, data, corpo = extrair_campos(texto)
        dados_estruturados.append({
            "id": i,
            "titulo": titulo,
            "data": data,
            "texto": corpo
        })

# Salvar o novo JSON
with open(saida, "w", encoding="utf-8") as f:
    json.dump(dados_estruturados, f, ensure_ascii=False, indent=2)

print(f"✅ Arquivo estruturado salvo em: {saida}")
