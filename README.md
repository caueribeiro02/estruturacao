# 🧹 Limpeza e Estruturação de Base JSON para Treinamento de NLP

Este projeto realiza a **limpeza, normalização e estruturação de um arquivo JSON de textos brutos**, transformando-o em um formato organizado com colunas **id, título, data e texto** — ideal para análise de dados, NLP (Processamento de Linguagem Natural) e modelagem com machine learning.

---

## 🚀 Funcionalidades

- ✅ Remove caracteres indesejados como `\n`, `\\`, `\r` e múltiplos espaços  
- 🧩 Exclui automaticamente colunas extras como `"Column7"`, `"Column10"`, etc.  
- 🧠 Extrai **título**, **data** e **texto principal** com expressões regulares  
- 🆔 Gera um campo de **ID único** para cada registro  
- 💾 Exporta o resultado em formato **JSON** (e opcionalmente CSV)

---

## 🗂️ Estrutura de Arquivos

### 📦 projeto-limpeza-json

### ├── dados_limpo.json # Arquivo original (entrada)

### ├── limpar_json.py # Script de limpeza (remove \n, , Column)

### ├── estruturar_json.py # Script de estruturação (id, título, data, texto)

### ├── dados_limpo_formatado.json # Saída após limpeza

### ├── dados_estruturado.json # Saída final estruturada

### └── README.md # Este arquivo


```yaml
## ⚙️ Requisitos

Certifique-se de ter o **Python 3.8+** instalado.
As bibliotecas utilizadas são nativas, então **não é necessário instalar nada adicional**.

```bash
python --version

```
---

## 🧠 Passo a Passo
### 1️⃣ Limpeza do JSON

Remove quebras de linha, barras invertidas e colunas desnecessárias:
```bash
python limpar_json.py
```

📄 Saída: dados_limpo_formatado.json

### 2️⃣ Estruturação Final

Extrai id, titulo, data e texto a partir do arquivo limpo:
```bash
python estruturar_json.py
```

📄 Saída: dados_estruturado.json

---

## 🧩 Exemplo de Saída Final
```json
[
  {
    "id": 1,
    "titulo": "SOLENIDADE DE MARIA SANTÍSSIMA MÃE DE DEUS",
    "data": "1° de Janeiro de 2013",
    "texto": "Queridos irmãos e irmãs, ... restante do conteúdo ..."
  },
  {
    "id": 2,
    "titulo": "SANTA MISSA NA SOLENIDADE DA EPIFANIA DO SENHOR",
    "data": "6 de Janeiro de 2013",
    "texto": "Amados irmãos e irmãs, ... restante do conteúdo ..."
  }
]

```

---

## 💡 Dica Extra

Se quiser exportar também para CSV (para análise em Pandas ou Excel), adicione o trecho abaixo no final do script estruturar_json.py:
```python
import pandas as pd
pd.DataFrame(dados_estruturados).to_csv("dados_estruturado.csv", index=False, encoding="utf-8-sig")

```

---

## 🧠 Possíveis Usos

- Treinamento de modelos de NLP (transformers, embeddings, classificação de texto)

- Construção de dashboards analíticos

- Análise semântica ou de sentimentos

- Criação de datasets históricos textuais limpos

---

## 🧑‍💻 Autor

Caue Ribeiro

📍 Projeto desenvolvido para limpeza e estruturação de dados textuais em Python.

---


