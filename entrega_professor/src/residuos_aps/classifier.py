"""Classificador interpretável: geometria + cor (HSV) na região mascarada.

Calibrado para fotos reais com fundo claro:
- Lata metálica: baixa saturação, V médio/alto, silhueta relativamente compacta
- PET: saturação maior (ex.: verde) e/ou elongação alta com gargalo
- Papelão: matiz marrom/âmbar, saturação moderada, forma mais retangular
"""

from __future__ import annotations

from dataclasses import dataclass

from .features import ContourFeatures
from .utils.errors import ValidationError


@dataclass
class ClassificationResult:
    label: str
    confidence: float
    rationale: str


def _elongation(aspect_ratio: float) -> float:
    """Razão do lado maior pelo menor (>= 1)."""
    if aspect_ratio <= 0:
        return 1.0
    return max(aspect_ratio, 1.0 / aspect_ratio)


def _clip01(value: float) -> float:
    return max(0.0, min(1.0, value))


def classify_rules(features: ContourFeatures) -> ClassificationResult:
    """Atribui PET | Lata | Papelao com geometria + cor."""
    if features is None:
        raise ValidationError("Features ausentes para classificação.")

    circ = float(features.circularity)
    extent = float(features.extent)
    solid = float(features.solidity)
    elong = _elongation(float(features.aspect_ratio))
    sat = float(features.mean_s)  # 0–255
    hue = float(features.mean_h)  # 0–179 (OpenCV)
    val = float(features.mean_v)

    # --- Sinais de cor ---
    # Metálico / acinzentado: saturação baixa
    metalness = _clip01((40.0 - sat) / 40.0)
    # Verde típico de PET (H ~35–95 no OpenCV)
    greenness = _clip01(1.0 - abs(hue - 60.0) / 40.0) * _clip01((sat - 25.0) / 60.0)
    # Marrom/âmbar de papelão (H baixo, sat moderada)
    brownness = _clip01(1.0 - abs(hue - 18.0) / 25.0) * _clip01((sat - 20.0) / 70.0)

    # --- Sinais geométricos ---
    # Máscara boa: alta solidity; máscara “furada” por reflexo: solidity baixa
    shape_ok = _clip01((solid - 0.55) / 0.35)
    elong_pet = _clip01((elong - 1.55) / 1.10)
    compact_lata = _clip01((2.40 - elong) / 1.00) * _clip01((circ - 0.35) / 0.40)
    rect_papelao = _clip01((0.72 - circ) / 0.35) * _clip01((extent + 0.15))

    # --- Escores finais ---
    score_lata = (
        0.45 * metalness
        + 0.25 * compact_lata
        + 0.20 * shape_ok
        + 0.10 * _clip01((val - 90.0) / 100.0)
    )
    # Penaliza lata se for claramente colorida/verde
    score_lata *= _clip01(1.0 - 0.85 * greenness)

    score_pet = (
        0.40 * elong_pet
        + 0.35 * greenness
        + 0.15 * shape_ok
        + 0.10 * _clip01((sat - 15.0) / 80.0)
    )
    # Se for bem metálico e pouco alongado “de garrafa”, reduz PET
    score_pet *= _clip01(1.0 - 0.55 * metalness * compact_lata)

    score_papelao = (
        0.45 * brownness
        + 0.30 * rect_papelao
        + 0.15 * shape_ok
        + 0.10 * _clip01((0.55 - metalness))
    )

    scores = {
        "PET": float(_clip01(score_pet)),
        "Lata": float(_clip01(score_lata)),
        "Papelao": float(_clip01(score_papelao)),
    }
    label = max(scores, key=scores.get)
    confidence = float(scores[label])
    rationale = (
        f"circ={circ:.3f}, elong={elong:.3f}, solid={solid:.3f}, "
        f"H={hue:.1f}, S={sat:.1f}, V={val:.1f} → {label} "
        f"(PET={scores['PET']:.2f}, Lata={scores['Lata']:.2f}, "
        f"Papelao={scores['Papelao']:.2f})"
    )
    return ClassificationResult(label=label, confidence=confidence, rationale=rationale)
