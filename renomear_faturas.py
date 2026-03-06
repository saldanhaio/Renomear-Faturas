"""
Script para renomear faturas da Roraima Energia S.A.
Padrão de saída: AAAA-MM-codigo_unico.pdf

Coloque as faturas em PDF na pasta 'input/' e execute o script.
Os arquivos renomeados serão salvos na pasta 'output/'.
"""

import os
import re
import shutil
import pdfplumber

INPUT_DIR = "input"
OUTPUT_DIR = "output"


def extrair_dados_fatura(caminho_pdf: str) -> tuple[str, str] | None:
    """Extrai o mês faturado e o Código Único da fatura."""
    try:
        with pdfplumber.open(caminho_pdf) as pdf:
            texto = ""
            for page in pdf.pages:
                texto += page.extract_text() or ""

        # O pdfplumber extrai assim (labels na linha 1, valores na linha 2 com lixo antes):
        # "Código Único Vencimento Mês Faturado\nBOA VISTA - RR\nCEP: 69.317-302 01573187 06/03/2026 02/2026"
        padrao_bloco = re.search(
            r'C[oó]digo\s+[ÚU]nico.*?M[eê]s\s+Faturado\s*\n.*?(\d{6,12})\s+[\d/]+\s+(\d{2}/\d{4})',
            texto, re.IGNORECASE | re.DOTALL
        )

        if padrao_bloco:
            codigo_uc = padrao_bloco.group(1).strip()
            mes_faturado = padrao_bloco.group(2).strip()
        else:
            print(f"  [AVISO] Código Único ou Mês Faturado não encontrado em: {caminho_pdf}")
            return None

        # Converte MM/AAAA → AAAA-MM
        mes, ano = mes_faturado.split("/")
        data_formatada = f"{ano}-{mes}"

        return data_formatada, codigo_uc

    except Exception as e:
        print(f"  [ERRO] Falha ao processar {caminho_pdf}: {e}")
        return None


def renomear_faturas():
    os.makedirs(INPUT_DIR, exist_ok=True)
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    pdfs = [f for f in os.listdir(INPUT_DIR) if f.lower().endswith(".pdf")]

    if not pdfs:
        print(f"Nenhum arquivo PDF encontrado na pasta '{INPUT_DIR}/'.")
        return

    print(f"Encontrados {len(pdfs)} arquivo(s) PDF. Processando...\n")

    sucesso = 0
    falhas = 0

    for nome_original in pdfs:
        caminho_original = os.path.join(INPUT_DIR, nome_original)
        print(f"Processando: {nome_original}")

        resultado = extrair_dados_fatura(caminho_original)

        if resultado is None:
            falhas += 1
            continue

        data_formatada, codigo_uc = resultado
        novo_nome = f"{data_formatada}-{codigo_uc}.pdf"
        caminho_destino = os.path.join(OUTPUT_DIR, novo_nome)

        # Evita sobrescrever se já existe arquivo com mesmo nome
        if os.path.exists(caminho_destino):
            base, ext = os.path.splitext(novo_nome)
            contador = 1
            while os.path.exists(caminho_destino):
                novo_nome = f"{base}_{contador}{ext}"
                caminho_destino = os.path.join(OUTPUT_DIR, novo_nome)
                contador += 1

        shutil.copy2(caminho_original, caminho_destino)
        print(f"  ✓ Renomeado para: {novo_nome}\n")
        sucesso += 1

    print("=" * 50)
    print(f"Concluído! {sucesso} fatura(s) renomeada(s), {falhas} falha(s).")
    print(f"Arquivos salvos em: '{OUTPUT_DIR}/'")


if __name__ == "__main__":
    renomear_faturas()