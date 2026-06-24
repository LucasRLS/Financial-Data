"""
================================================================================
EXTRATOR DE DADOS - NOTAS DE INVESTIMENTO NUBANK
================================================================================
Ferramenta para extração automatizada de dados de PDFs de notas de investimento
da Nu Investimentos S.A. (corretora Nubank).

Funcionalidades:
- Extração de texto estruturado de PDFs
- Extração de tabelas com dados de operações
- Exportação em múltiplos formatos (JSON, CSV)
- Validação de estrutura de dados

Dependências:
- pdfplumber: Extração de texto e tabelas de PDFs
- json: Serialização de dados estruturados
- csv: Manipulação de dados em formato CSV
- os: Operações de sistema de arquivos

Autor: Sistema de Análise de Investimentos
Data de Criação: 2026-06-24
Versão: 1.0.0
================================================================================
"""

import pdfplumber
import json
import os
import csv
from pathlib import Path
from typing import Dict, List, Any, Optional


class ExtratordeDadosPDF:
    """
    Classe responsável pela extração de dados de PDFs de notas de investimento.
    
    Atributos:
        caminho_pdf (str): Caminho completo do arquivo PDF
        dados_extraidos (dict): Dicionário com dados extraídos
        tabelas (list): Lista de tabelas extraídas do PDF
    """
    
    def __init__(self, caminho_pdf: str):
        """
        Inicializa o extrator com o caminho do PDF.
        
        Args:
            caminho_pdf (str): Caminho completo do arquivo PDF
            
        Raises:
            FileNotFoundError: Se o arquivo PDF não existir
        """
        if not os.path.exists(caminho_pdf):
            raise FileNotFoundError(f"Arquivo não encontrado: {caminho_pdf}")
        
        self.caminho_pdf = caminho_pdf
        self.nome_arquivo = os.path.basename(caminho_pdf)
        self.dados_extraidos = {}
        self.tabelas = []
        
    def extrair_texto(self) -> str:
        """
        Extrai todo o texto do PDF.
        
        Returns:
            str: Texto completo extraído de todas as páginas
        """
        texto_completo = ""
        
        try:
            with pdfplumber.open(self.caminho_pdf) as pdf:
                # Iterar por cada página do PDF
                for numero_pagina, pagina in enumerate(pdf.pages, 1):
                    texto_pagina = pagina.extract_text()
                    if texto_pagina:
                        texto_completo += f"--- PÁGINA {numero_pagina} ---\n"
                        texto_completo += texto_pagina + "\n\n"
                        
        except Exception as e:
            print(f"Erro ao extrair texto: {e}")
            return ""
        
        return texto_completo
    
    def extrair_tabelas(self) -> List[Dict[str, Any]]:
        """
        Extrai todas as tabelas do PDF.
        
        Returns:
            List[Dict]: Lista de dicionários contendo informações das tabelas
                       (página, número, dados)
        """
        tabelas_encontradas = []
        
        try:
            with pdfplumber.open(self.caminho_pdf) as pdf:
                # Iterar por cada página do PDF
                for numero_pagina, pagina in enumerate(pdf.pages, 1):
                    tabelas = pagina.extract_tables()
                    
                    if tabelas:
                        # Processar cada tabela encontrada na página
                        for numero_tabela, dados_tabela in enumerate(tabelas, 1):
                            if dados_tabela:
                                tabelas_encontradas.append({
                                    "pagina": numero_pagina,
                                    "numero_tabela": numero_tabela,
                                    "dados": dados_tabela,
                                    "dimensoes": {
                                        "linhas": len(dados_tabela),
                                        "colunas": len(dados_tabela[0]) if dados_tabela else 0
                                    }
                                })
                                
        except Exception as e:
            print(f"Erro ao extrair tabelas: {e}")
            return []
        
        self.tabelas = tabelas_encontradas
        return tabelas_encontradas
    
    def processar_operacao_bovespa(self, linha_tabela: List[str]) -> Dict[str, Any]:
        """
        Processa uma linha de operação BOVESPA extraída da tabela.
        
        Args:
            linha_tabela (List[str]): Linha da tabela com dados da operação
            
        Returns:
            Dict: Dicionário com dados estruturados da operação
        """
        # Mapeamento de tipos de operação
        tipo_compra_venda_map = {
            'C': 'Compra',
            'V': 'Venda',
            'D': 'Day-Trade'
        }
        
        # Extrair dados com validação
        operacao = {
            "mercado": linha_tabela[0] if len(linha_tabela) > 0 else None,
            "tipo_cv": tipo_compra_venda_map.get(linha_tabela[1], linha_tabela[1]) if len(linha_tabela) > 1 else None,
            "tipo_mercado": linha_tabela[2] if len(linha_tabela) > 2 else None,
            "especificacao": linha_tabela[3] if len(linha_tabela) > 3 else None,
            "quantidade": linha_tabela[5] if len(linha_tabela) > 5 else None,
            "preco": linha_tabela[6] if len(linha_tabela) > 6 else None,
            "valor": linha_tabela[7] if len(linha_tabela) > 7 else None,
        }
        return operacao
    
    def extrair_completo(self) -> Dict[str, Any]:
        """
        Realiza extração completa do PDF (texto e tabelas).
        
        Returns:
            Dict: Dicionário com todos os dados extraídos
        """
        texto = self.extrair_texto()
        tabelas = self.extrair_tabelas()
        
        self.dados_extraidos = {
            "arquivo": self.nome_arquivo,
            "caminho_completo": self.caminho_pdf,
            "total_paginas": len(pdfplumber.open(self.caminho_pdf).pages),
            "total_tabelas": len(tabelas),
            "texto_completo": texto,
            "tabelas": tabelas,
            "data_extracao": pd.Timestamp.now().isoformat() if 'pd' in dir() else None
        }
        
        return self.dados_extraidos
    
    def salvar_json(self, caminho_saida: str) -> bool:
        """
        Salva dados extraídos em formato JSON.
        
        Args:
            caminho_saida (str): Caminho do arquivo de saída
            
        Returns:
            bool: True se salvo com sucesso, False caso contrário
        """
        try:
            # Criar diretório se não existir
            Path(caminho_saida).parent.mkdir(parents=True, exist_ok=True)
            
            with open(caminho_saida, 'w', encoding='utf-8') as f:
                json.dump(self.dados_extraidos, f, ensure_ascii=False, indent=2)
            
            print(f"✓ Dados JSON salvos em: {caminho_saida}")
            return True
            
        except Exception as e:
            print(f"Erro ao salvar JSON: {e}")
            return False
    
    def salvar_csv(self, caminho_saida: str, tabela_index: int = 0) -> bool:
        """
        Salva primeira tabela extraída em formato CSV.
        
        Args:
            caminho_saida (str): Caminho do arquivo de saída
            tabela_index (int): Índice da tabela a exportar (padrão: 0)
            
        Returns:
            bool: True se salvo com sucesso, False caso contrário
        """
        try:
            if not self.tabelas or tabela_index >= len(self.tabelas):
                print("Nenhuma tabela disponível para exportar")
                return False
            
            # Criar diretório se não existir
            Path(caminho_saida).parent.mkdir(parents=True, exist_ok=True)
            
            dados_tabela = self.tabelas[tabela_index]["dados"]
            
            with open(caminho_saida, 'w', newline='', encoding='utf-8') as f:
                escritor = csv.writer(f)
                # Escrever todas as linhas da tabela
                escritor.writerows(dados_tabela)
            
            print(f"✓ Dados CSV salvos em: {caminho_saida}")
            return True
            
        except Exception as e:
            print(f"Erro ao salvar CSV: {e}")
            return False


def processar_multiplos_pdfs(diretorio_entrada: str, diretorio_saida: str) -> None:
    """
    Processa todos os PDFs de um diretório.
    
    Args:
        diretorio_entrada (str): Diretório contendo os PDFs
        diretorio_saida (str): Diretório para salvar os dados extraídos
    """
    # Criar diretório de saída se não existir
    Path(diretorio_saida).mkdir(parents=True, exist_ok=True)
    
    # Encontrar todos os arquivos PDF
    arquivos_pdf = list(Path(diretorio_entrada).glob("*.pdf"))
    
    if not arquivos_pdf:
        print(f"Nenhum arquivo PDF encontrado em: {diretorio_entrada}")
        return
    
    print(f"Processando {len(arquivos_pdf)} arquivo(s) PDF...\n")
    
    # Processar cada PDF
    for indice, arquivo_pdf in enumerate(arquivos_pdf, 1):
        print(f"[{indice}/{len(arquivos_pdf)}] Processando: {arquivo_pdf.name}")
        
        try:
            # Criar extrator e processar
            extrator = ExtratordeDadosPDF(str(arquivo_pdf))
            extrator.extrair_completo()
            
            # Salvar em múltiplos formatos
            nome_base = arquivo_pdf.stem
            extrator.salvar_json(os.path.join(diretorio_saida, f"{nome_base}_dados.json"))
            extrator.salvar_csv(os.path.join(diretorio_saida, f"{nome_base}_dados.csv"))
            
            print(f"✓ {arquivo_pdf.name} processado com sucesso\n")
            
        except Exception as e:
            print(f"✗ Erro ao processar {arquivo_pdf.name}: {e}\n")


if __name__ == "__main__":
    """
    Ponto de entrada do script. Define caminhos e executa processamento.
    """
    # Definir caminhos
    pasta_raiz = Path(__file__).parent.parent.parent
    pasta_notas = pasta_raiz / "Notas" / "NuBank"
    pasta_saida = pasta_raiz / "dados_extraidos"
    
    # Validar existência da pasta de notas
    if not pasta_notas.exists():
        print(f"Erro: Pasta de notas não encontrada em {pasta_notas}")
    else:
        # Processar todos os PDFs
        processar_multiplos_pdfs(str(pasta_notas), str(pasta_saida))
