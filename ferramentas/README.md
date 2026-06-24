# Financial Data - Ferramentas de Extração

## Descrição

Conjunto de ferramentas para extração, processamento e análise de dados de notas de investimento da Nu Investimentos S.A.

## Estrutura

```
ferramentas/
├── extracoes/
│   ├── extrator_pdf.py       # Classe principal de extração
│   ├── requirements.txt       # Dependências Python
│   └── README.md             # Documentação da ferramenta
└── README.md                 # Este arquivo
```

## Instalação

### Dependências
```bash
pip install -r ferramentas/extracoes/requirements.txt
```

## Uso

### Extração de um único PDF
```python
from extrator_pdf import ExtratordeDadosPDF

extrator = ExtratordeDadosPDF("Notas/NuBank/17011.pdf")
dados = extrator.extrair_completo()

# Salvar em diferentes formatos
extrator.salvar_json("dados_extraidos/17011_dados.json")
extrator.salvar_csv("dados_extraidos/17011_dados.csv")
```

### Processamento em lote
```python
from extrator_pdf import processar_multiplos_pdfs

processar_multiplos_pdfs(
    "Notas/NuBank/",
    "dados_extraidos/"
)
```

## Formatos de Saída

### JSON
Exporta dados estruturados com:
- Metadados do arquivo (nome, caminho, total de páginas)
- Texto completo extraído
- Tabelas estruturadas
- Dimensões e informações de layout

### CSV
Exporta tabelas em formato tabulado para análise em ferramentas como Excel/Pandas

## Funcionalidades

✅ Extração de texto estruturado de PDFs  
✅ Detecção e extração de tabelas  
✅ Processamento em lote  
✅ Exportação em JSON e CSV  
✅ Validação de estrutura  
✅ Tratamento robusto de erros  

## Requisitos

- Python 3.8+
- pdfplumber
- pathlib
- csv
- json

## Versão

v1.0.0 - 2026-06-24
