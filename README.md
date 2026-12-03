# APS UNIP — Classificação e Segmentação de Resíduos Sólidos

Aplicação de Processamento Digital de Imagens (OpenCV) e Visão Computacional para apoiar a automação da coleta seletiva (PET, lata de alumínio e papelão).

**Disciplina:** Atividades Práticas Supervisionadas (5º/6º CC)  
**Integrante:** Letícia Mateus Antunes de Melo  
**Orientador:** Mario Quinello  
**GUI:** Streamlit  
**Repositório:** https://github.com/leticiamantunesm/aps-residuos-reciclaveis  

## Destaques do pipeline

- Filtragem: Gaussiano / mediana  
- Segmentação default: **`bg_distance`** (também Otsu e adaptativa)  
- Morfologia com preenchimento de buracos (reflexos em latas)  
- Classificação interpretável: geometria + HSV  
- Acurácia sintética (36 imgs): **97,22%** com Gaussiano + `bg_distance`

## Estrutura

- `src/residuos_aps/` — pipeline modular de PDI  
- `app/` — Streamlit e CLI  
- `docs/relatorio/` — capítulos do trabalho + DOCX  
- `data/raw/`, `data/raw_real/` — datasets  

## Ambiente

```bash
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Execução

```bash
# dataset sintético + avaliação (default alinhado ao código)
python scripts/generate_synthetic_dataset.py --n 12
python scripts/evaluate_dataset.py --denoise gaussian --threshold bg_distance

# testes
python -m pytest tests -q

# GUI
streamlit run app/gui_streamlit.py

# CLI
python app/cli.py --image data/raw_real/lata/lata_prata.jpg --threshold bg_distance
```

## Relatório (entrega ao professor)

- **Pasta enxuta para avaliação:** `entrega_professor/` (código + DOCX + capítulos, sem imagens)  
- Capítulos Markdown (projeto completo): `docs/relatorio/`  
- DOCX: `docs/APS_Residuos_Reciclaveis_Leticia_Melo.docx`  
- Regenerar DOCX: `python scripts/build_aps_docx.py`

## Formatação (manual APS)

- Fonte: Arial 12 | Espaçamento: 1,5 | A4 | Margens laterais: **2,5 cm**
