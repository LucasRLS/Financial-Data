import pdfplumber
import json
import os

pdf_path = r'c:\Users\lucas\OneDrive\Desktop\AI Projects\Financial Data\Notas\NuBank\17011.pdf'

try:
    with pdfplumber.open(pdf_path) as pdf:
        print(f"Total de páginas: {len(pdf.pages)}\n")
        
        # Extrair texto de todas as páginas
        full_text = ""
        for i, page in enumerate(pdf.pages):
            print(f"--- PÁGINA {i+1} ---")
            text = page.extract_text()
            if text:
                print(text[:1000])  # Primeiras 1000 caracteres
                full_text += text + "\n"
            else:
                print("Página sem texto extraível")
            print("\n")
        
        # Tentar extrair tabelas
        print("\n=== TABELAS DETECTADAS ===")
        all_tables = []
        for page_num, page in enumerate(pdf.pages):
            tables = page.extract_tables()
            if tables:
                print(f"\nPágina {page_num + 1}: {len(tables)} tabela(s)")
                for table_idx, table in enumerate(tables):
                    if table:
                        print(f"\n--- Tabela {table_idx + 1} (Página {page_num + 1}) ---")
                        print(f"Dimensões: {len(table)} linhas x {len(table[0]) if table else 0} colunas")
                        
                        # Mostrar primeiras linhas
                        for row_idx, row in enumerate(table[:5]):
                            print(f"Linha {row_idx + 1}: {row}")
                        
                        all_tables.append({
                            "page": page_num + 1,
                            "table_num": table_idx + 1,
                            "data": table
                        })
        
        # Salvar dados estruturados
        output = {
            "arquivo": os.path.basename(pdf_path),
            "total_paginas": len(pdf.pages),
            "total_tabelas": len(all_tables),
            "texto_completo": full_text,
            "tabelas": all_tables
        }
        
        # Salvar como JSON
        output_json = r'c:\Users\lucas\OneDrive\Desktop\AI Projects\Financial Data\dados_extraidos\17011_extracoes.json'
        with open(output_json, 'w', encoding='utf-8') as f:
            json.dump(output, f, ensure_ascii=False, indent=2)
        
        print(f"\n✓ Dados extraídos salvos em: {output_json}")
                        
except Exception as e:
    print(f"Erro ao processar PDF: {e}")
    import traceback
    traceback.print_exc()
