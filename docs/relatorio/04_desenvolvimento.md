# 4 DESENVOLVIMENTO

**Identificação**  
Integrante: Letícia Mateus Antunes de Melo  
Orientador: Mario Quinello  

---

## 4.1 Ferramentas utilizadas

| Ferramenta | Função no projeto |
|------------|-------------------|
| Python 3.10+ | Linguagem principal |
| OpenCV (`opencv-python`) | Aquisição, filtros, limiar, morfologia, contornos, HSV |
| NumPy | Arrays e operações numéricas |
| Matplotlib | Mosaicos “antes/depois” |
| Streamlit | Interface gráfica de demonstração |
| pytest | Testes unitários e de integração |
| Git / GitHub | Versionamento (`leticiamantunesm/aps-residuos-reciclaveis`) |

Ambiente via `requirements.txt` e `.venv`.

## 4.2 Arquitetura do software

1. **Núcleo** (`src/residuos_aps/`): aquisição, *preprocessing*, *segmentation* (incluindo `bg_distance`), *morphology* (com *fill*), *features* (geometria + HSV), *classifier*, orquestrados por `pipeline.py`.  
2. **Apresentação:** `app/gui_streamlit.py` e `app/cli.py`.  
3. **Dados:** `data/raw/`, `data/raw_real/`, `data/results/`.  
4. **Documentação:** `docs/relatorio/` e DOCX compilado.

## 4.3 Implementação das etapas do pipeline

### 4.3.1 Aquisição e redimensionamento

Carga com `cv2.imread` e redimensionamento (maior lado 640 px, `INTER_AREA`).

### 4.3.2 Filtragem

Gaussiano (\(k=5\), \(\sigma=1{,}2\)) ou mediana (\(k=5\)), selecionáveis na Streamlit.

### 4.3.3 Segmentação

Três métodos:

| Método | Uso |
|--------|-----|
| **`bg_distance` (default)** | Distância euclidiana BGR à cor média da borda + Otsu; robusto a latas com reflexo |
| **Otsu** | Limiar global no cinza (didático / cenas sem *highlight* crítico) |
| **Adaptativa** | Iluminação irregular |

Após a binarização, `ensure_object_white` corrige a polaridade para o `findContours`.

### 4.3.4 Morfologia

Abertura + fechamento reforçado + **preenchimento de buracos** (*flood fill*), regenerando o interior quando reflexos furam a máscara.

### 4.3.5 Características e classificação

Descritores: área, perímetro, circularidade, *aspect ratio*/elongação, *extent*, *solidity*, \(\bar{H}\), \(\bar{S}\), \(\bar{V}\).  
Classificador por regras combina metalicidade (baixa \(S\)), esverdeamento, tom marrom e geometria.

## 4.4 Metodologia de testes

### 4.4.1 Dataset sintético

36 imagens (`scripts/generate_synthetic_dataset.py`, 12 por classe), fundo claro e silhuetas controladas.

### 4.4.2 Fotos reais (validação qualitativa)

Três imagens com fundo branco: garrafa PET verde, lata de alumínio e caixa de papelão (`data/raw_real/`). Serviram para diagnosticar a falha clássica **lata→PET** sob Otsu puro e validar a correção.

### 4.4.3 Testes automatizados

`pytest`: filtragem, segmentação/morfologia, integração do *pipeline* e caso sintético de lata com `bg_distance`. Resultado: **8 passed**.

### 4.4.4 Avaliação em lote

`scripts/evaluate_dataset.py` gera CSV, `summary.json` e mosaicos.

## 4.5 Resultados qualitativos

### 4.5.1 Diagnóstico do erro em foto real (lata)

Com **Otsu no cinza**, os reflexos brancos da lata fundiam-se ao fundo: a máscara virava colunas alongadas e o sistema predizia **PET**. Com **`bg_distance` + fill**, a silhueta da lata é recuperada e a classe correta é atribuída.

Figuras de referência (fotos reais, Gaussiano + `bg_distance`):

- `docs/figuras/fixed_PET.png`  
- `docs/figuras/fixed_Lata.png`  
- `docs/figuras/fixed_Papelao.png`  

### 4.5.2 Dataset sintético

Mosaicos exemplares em `docs/figuras/` (`PET_synth_*`, `Lata_synth_*`, `Papelao_synth_*`).

## 4.6 Resultados quantitativos

### 4.6.1 Configuração atual (default): Gaussiano + `bg_distance`

| Métrica | Valor |
|---------|-------|
| Imagens sintéticas | 36 |
| Sem contorno | 0 |
| **Acurácia** | **97,22%** (35/36) |

**Matriz de confusão:**

|  | PET | Lata | Papelão |
|--|-----|------|---------|
| **PET** | 12 | 0 | 0 |
| **Lata** | 0 | 12 | 0 |
| **Papelão** | 0 | 1 | 11 |

### 4.6.2 Fotos reais (amostra de validação)

| Imagem | Esperado | Previsto |
|--------|----------|----------|
| Garrafa verde | PET | PET |
| Lata prata | Lata | Lata |
| Caixa de papelão | Papelão | Papelão |

**3/3 corretas** na amostra apresentada.

### 4.6.3 Comparativo com a versão anterior (só geometria + Otsu)

| Configuração | Acurácia (sintético) | Observação em foto real de lata |
|--------------|----------------------|----------------------------------|
| Gaussiano + Otsu (versão inicial calibrada) | 88,89% | Máscara furada → predizia PET |
| Gaussiano + `bg_distance` + HSV (versão atual) | **97,22%** | Lata correta |

### 4.6.4 Análise

A subida de desempenho no sintético e a correção da lata real confirmam que **qualidade da máscara** e **cor** são tão importantes quanto elongação isolada. O único erro residual no sintético (papelão→lata) é coerente com sobreposição geométrica ocasional.

## 4.7 Discussão e limitações

1. Fundo deve ser relativamente homogêneo para `bg_distance`.  
2. PET incolor / latas com rótulo colorido podem enfraquecer o sinal HSV.  
3. Amostra real ainda pequena — recomenda-se ampliar para 10–15 fotos/classe.  
4. Evolução natural: k-NN/SVM/CNN sobre \(\mathbf{x}\) ou recortes mascarados (Cap. 3).

## 4.8 Interface de demonstração

Na Streamlit, o default de segmentação é **`bg_distance`**. O usuário pode comparar com Otsu/adaptativa e inspecionar mosaico + *rationale* (incluindo \(H,S,V\)).
