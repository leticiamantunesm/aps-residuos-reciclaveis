# Dataset — resíduos recicláveis (APS)

## Organização

```text
data/raw/pet|lata|papelao/   # sintético (synth_*.png)
data/raw_real/pet|lata|papelao/  # fotos reais de validação
data/results/                # mosaicos e métricas
```

## Sintético

```bash
.\.venv\Scripts\python.exe scripts\generate_synthetic_dataset.py --n 12
.\.venv\Scripts\python.exe scripts\evaluate_dataset.py --denoise gaussian --threshold bg_distance
```

Baseline atual: **97,22%** (Gaussiano + `bg_distance`).

## Fotos reais

Protocolo: fundo claro, 1 objeto, luz estável, 10–15 fotos/classe (meta).

Amostra já usada na validação:

- `raw_real/pet/garrafa_verde.jpg` → PET  
- `raw_real/lata/lata_prata.jpg` → Lata  
- `raw_real/papelao/caixa.jpg` → Papelão  

**Importante:** na GUI, use segmentação **`bg_distance`** (default). Otsu puro em latas metálicas pode furar a máscara nos reflexos e classificar como PET.
