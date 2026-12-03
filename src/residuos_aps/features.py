"""Extração de características geométricas e de cor a partir da máscara."""

from __future__ import annotations

from dataclasses import asdict, dataclass

import cv2
import numpy as np

from .config import MIN_CONTOUR_AREA
from .utils.errors import ValidationError


@dataclass
class ContourFeatures:
    area: float
    perimeter: float
    circularity: float
    aspect_ratio: float
    extent: float
    solidity: float
    # Cor média na região do objeto (HSV) — ajuda a separar lata metálica de PET
    mean_h: float = 0.0
    mean_s: float = 0.0
    mean_v: float = 0.0

    def to_dict(self) -> dict:
        return asdict(self)


def find_main_contour(
    binary: np.ndarray,
    min_area: float = MIN_CONTOUR_AREA,
) -> np.ndarray | None:
    """Retorna o maior contorno acima de `min_area`, ou None."""
    if binary is None or binary.size == 0:
        raise ValidationError("Máscara vazia em find_main_contour.")
    contours, _ = cv2.findContours(binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        return None
    main = max(contours, key=cv2.contourArea)
    if cv2.contourArea(main) < min_area:
        return None
    return main


def extract_features(
    contour: np.ndarray,
    image_bgr: np.ndarray | None = None,
    mask: np.ndarray | None = None,
) -> ContourFeatures:
    """Calcula descritores geométricos e, se possível, médias HSV do objeto."""
    area = float(cv2.contourArea(contour))
    perimeter = float(cv2.arcLength(contour, True))
    circularity = 0.0 if perimeter == 0 else float(4.0 * np.pi * area / (perimeter**2))

    x, y, w, h = cv2.boundingRect(contour)
    aspect_ratio = float(w) / float(h) if h > 0 else 0.0
    rect_area = float(w * h)
    extent = float(area / rect_area) if rect_area > 0 else 0.0

    hull = cv2.convexHull(contour)
    hull_area = float(cv2.contourArea(hull))
    solidity = float(area / hull_area) if hull_area > 0 else 0.0

    mean_h = mean_s = mean_v = 0.0
    if image_bgr is not None and mask is not None and image_bgr.ndim == 3:
        hsv = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2HSV)
        pixels = hsv[mask > 0]
        if len(pixels) > 0:
            mean_h, mean_s, mean_v = (float(v) for v in pixels.mean(axis=0))

    return ContourFeatures(
        area=area,
        perimeter=perimeter,
        circularity=circularity,
        aspect_ratio=aspect_ratio,
        extent=extent,
        solidity=solidity,
        mean_h=mean_h,
        mean_s=mean_s,
        mean_v=mean_v,
    )
