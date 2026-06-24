# Registro de Análise de Investimentos - Nubank

## Data de Início
2026-06-24

## Estrutura do Projeto
- **Notas/NuBank/**: Pasta com os PDFs das notas de investimento (10 arquivos)
- **dados_extraidos/**: Pasta para armazenar dados extraídos dos PDFs
- **registro/**: Pasta com documentação do processo

## PDFs Identificados
1. 17011.pdf
2. 18195.pdf
3. 19736.pdf
4. 20618.pdf
5. 20912.pdf
6. 21427.pdf
7. 21824.pdf
8. 23873.pdf
9. 392046.pdf
10. 853137.pdf

## Etapas do Projeto

### Etapa 1: Extração de Dados
- [ ] Análise do primeiro PDF (17011.pdf) - extração manual para validação
- [ ] Confirmação de estrutura de dados com usuário
- [ ] Processamento dos demais PDFs
- [ ] Consolidação de todos os dados

### Etapa 2: Organização de Dados
- [ ] Padronização de formatos
- [ ] Criação de estrutura de banco de dados

### Etapa 3: Análise
- [ ] Análise geral do portfólio
- [ ] Cálculos de rentabilidade
- [ ] Identificação de padrões

---

## Notas do Processo

### 2026-06-24 - Etapa 1: Primeiro PDF Analisado

**Arquivo**: 17011.pdf
**Corretora**: Nu Investimentos S.A.
**Data da Operação**: 30/09/2025

**Dados Extraídos**:
- **Cliente**: LUCAS RAFAEL LEANDRO SILVA (CPF: 379.112.978-35)
- **Operação**: Compra (C)
- **Ativo**: AUVP11 CI (Ações)
- **Quantidade**: 4
- **Preço Unitário**: R$ 105,43
- **Valor Total**: R$ 421,72
- **Tipo**: Day-Trade (D)
- **Valor Líquido**: -R$ 421,81 (após taxas)
- **Taxas Totais**: R$ 0,12

**Arquivos Gerados**:
- `dados_extraidos/17011_extracoes.json` - Dados estruturados em JSON
- `dados_extraidos/17011_extracoes.csv` - Dados em formato CSV

**Próximos Passos**:
1. Validação manual dos dados extraídos
2. Processamento dos 9 PDFs restantes
3. Consolidação de todos os dados
