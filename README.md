# 📊 Financial Data - Análise de Investimentos

Sistema integrado para análise, extração e processamento de dados de investimentos de notas de operação da Nu Investimentos S.A.

## 🎯 Objetivo

Organizar, extrair e analisar dados de notas de investimento para gerar insights sobre o portfólio de investimentos.

## 📁 Estrutura do Projeto

```
Financial Data/
├── .github/                  # Configurações do GitHub
│   └── workflows/           # GitHub Actions
├── ferramentas/             # Ferramentas de processamento
│   ├── extracoes/
│   │   ├── extrator_pdf.py  # Classe de extração de PDFs
│   │   └── requirements.txt  # Dependências
│   └── README.md
├── Notas/
│   └── NuBank/              # PDFs das notas de investimento
├── dados_extraidos/         # Dados processados (JSON, CSV)
├── registro/                # Documentação de processo
│   └── analise_investimentos.md
├── .gitignore
└── README.md
```

## 🚀 Início Rápido

### Pré-requisitos
- Python 3.8+
- pip

### Instalação

1. Clone o repositório
```bash
git clone https://github.com/[usuario]/Financial-Data.git
cd Financial-Data
```

2. Instale as dependências
```bash
pip install -r ferramentas/extracoes/requirements.txt
```

### Uso

#### Extrair dados de um único PDF
```bash
python ferramentas/extracoes/extrator_pdf.py
```

#### Processamento em lote
```python
from ferramentas.extracoes.extrator_pdf import processar_multiplos_pdfs

processar_multiplos_pdfs("Notas/NuBank/", "dados_extraidos/")
```

## 📋 Funcionalidades

✅ **Extração de PDFs** - Extrai texto e tabelas de notas de investimento  
✅ **Processamento em lote** - Processa múltiplos PDFs automaticamente  
✅ **Múltiplos formatos** - Exporta em JSON, CSV  
✅ **Documentação** - Registro estruturado de todas as etapas  
✅ **Validação** - Verifica integridade dos dados  

## 📊 Formatos de Saída

### JSON
Estrutura completa com metadados, texto e tabelas

### CSV
Formato tabulado para análise em ferramentas externas

## 🔄 Workflow

1. **Extração** - Dados são extraídos dos PDFs
2. **Processamento** - Dados são estruturados e validados
3. **Armazenamento** - Dados são salvos em múltiplos formatos
4. **Análise** - Dados são analisados para gerar insights

## 📝 Registro de Processo

Veja [registro/analise_investimentos.md](registro/analise_investimentos.md) para documentação completa de cada etapa do processo.

## 🛠️ Tecnologias

- **Python 3.8+**
- **pdfplumber** - Extração de PDFs
- **pandas** - Análise de dados
- **GitHub Actions** - CI/CD

## 📄 Licença

Projeto pessoal - Todos os direitos reservados

## 👤 Autor

Lucas Rafael Leandro Silva

## 📞 Contato

Para dúvidas ou sugestões, abra uma issue no GitHub.

---

**Última atualização**: 2026-06-24
