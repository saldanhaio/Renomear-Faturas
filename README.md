# 📄 Renomeador de Faturas — Roraima Energia S.A.

Script Python para renomear automaticamente faturas em PDF da Roraima Energia, extraindo o **Código Único** e o **Mês Faturado** diretamente do documento.

---

## 📁 Estrutura esperada

```
pasta-do-projeto/
├── renomear_faturas.py
├── input/        ← coloque os PDFs aqui
└── output/       ← arquivos renomeados aparecem aqui
```

---

## ✅ Pré-requisitos

- Python 3.10 ou superior
- Biblioteca `pdfplumber`

### Instalação da dependência

```bash
pip install pdfplumber
```

---

## ▶️ Como usar

1. Coloque os arquivos PDF das faturas na pasta `input/`
2. Execute o script:

```bash
python renomear_faturas.py
```

3. Os arquivos renomeados estarão disponíveis na pasta `output/`

> Os arquivos originais **não são alterados** — o script faz uma cópia renomeada.

---

## 📝 Padrão de nomenclatura

Os arquivos são renomeados seguindo o formato:

```
AAAA-MM-CODIGOUNICO.pdf
```

**Exemplos:**

| Arquivo original | Arquivo renomeado |
|---|---|
| `dc2894e2-18bb-4734(...).pdf` | `2026-02-00971332.pdf` |
| `f3fcd2b7-f25b-4aee(...).pdf` | `2026-01-01318136.pdf` |

---

## ⚙️ Como o script funciona

1. Varre todos os arquivos `.pdf` dentro da pasta `input/`
2. Para cada arquivo, extrai o texto completo usando `pdfplumber`
3. Localiza o **Código Único** e o **Mês Faturado** via expressão regular
4. Monta o novo nome no formato `AAAA-MM-CODIGOUNICO.pdf`
5. Salva uma cópia renomeada na pasta `output/`
6. Caso já exista um arquivo com o mesmo nome em `output/`, adiciona um sufixo numérico (`_1`, `_2`, etc.) para evitar sobrescrita

---

## 🔧 Configuração

As pastas de entrada e saída podem ser alteradas no início do script:

```python
INPUT_DIR = "input"   # pasta com os PDFs originais
OUTPUT_DIR = "output" # pasta onde os arquivos renomeados serão salvos
```

Para usar caminhos absolutos no Windows, por exemplo:

```python
INPUT_DIR = r"C:\Users\Samuel\Documents\faturas\input"
OUTPUT_DIR = r"C:\Users\Samuel\Documents\faturas\output"
```

---

## ⚠️ Observações

- O script foi desenvolvido e testado para faturas da **Roraima Energia S.A.**
- Faturas de outras distribuidoras podem ter layout diferente e não ser reconhecidas
- Se um PDF não contiver o Código Único ou o Mês Faturado no formato esperado, o script exibe um aviso e pula o arquivo sem interromper o processamento dos demais
