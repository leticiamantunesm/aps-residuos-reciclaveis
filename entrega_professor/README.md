# APS UNIP — Entrega para avaliação (versão enxuta)

**Disciplina:** Atividades Práticas Supervisionadas (5º/6º CC)  
**Tema:** Classificação e Segmentação de Resíduos Sólidos (PET, lata, papelão)  
**Integrante:** Letícia Mateus Antunes de Melo  
**Orientador:** Mario Quinello  

Esta pasta contém **apenas o necessário para avaliação**: código-fonte, relatório acadêmico e instruções de execução.  
**Não inclui** imagens de dataset, mosaicos PNG, notebooks nem arquivos auxiliares de desenvolvimento.

---

## Conteúdo

| Item | Descrição |
|------|-----------|
| `src/residuos_aps/` | Pipeline de PDI (aquisição → classificação) |
| `app/` | Interface Streamlit + CLI |
| `docs/APS_Residuos_Reciclaveis_Leticia_Melo.docx` | Relatório formatado (entrega principal) |
| `docs/relatorio/` | Capítulos em Markdown (fonte do texto) |
| `docs/ficha_aps.md` | Ficha de atividades |
| `tests/` | Testes automatizados (`pytest`) |
| `scripts/` | Geração/avaliação (opcional) e compilação do DOCX |
| `requirements.txt` | Dependências Python |

---

## Como executar a demonstração

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app/gui_streamlit.py
```

1. Abra **http://localhost:8501**  
2. Envie uma imagem própria (fundo claro, 1 objeto)  
3. Na barra lateral, use segmentação **`bg_distance`** (default)

CLI (com uma imagem local):

```powershell
python app/cli.py --image CAMINHO\da\imagem.jpg --threshold bg_distance
```

Testes:

```powershell
python -m pytest tests -q
```

---

## O que foi omitido de propósito

- Imagens sintéticas/reais (`data/raw`, `data/raw_real`)  
- Figuras/mosaicos gerados (`docs/figuras`, `data/results`)  
- Ambiente virtual, caches e arquivos de IDE  

O relatório DOCX já descreve resultados e metodologia; a demonstração usa upload na Streamlit.
