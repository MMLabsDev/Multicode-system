"""Detección de los formatos de texto compatibles con MultiCode."""

import re

from multicode.core.translator import DecodeError, decode

# El orden conserva la prioridad de detectar() cuando hay varias opciones.
_FORMATOS = (
    ("Unicode", "unicode", re.compile(r"U\+[0-9A-Fa-f]{4,6}")),
    ("Binario", "binary", re.compile(r"[01]{1,21}")),
    ("ASCII", "ascii", re.compile(r"0|[1-9][0-9]{0,6}")),
    ("Hexadecimal", "hexadecimal", re.compile(r"[0-9A-Fa-f]+")),
    ("Base64", "base64", re.compile(r"[A-Za-z0-9+/]+={0,2}")),
)


def detectar_formatos(texto: str) -> list[str]:
    """Devuelve los formatos que admiten la entrada completa, en orden de prioridad."""
    texto = texto.strip()
    bloques = texto.split()
    if not bloques:
        return ["Texto normal"]

    formatos = []
    for nombre, codec, patron in _FORMATOS:
        if codec == "base64" and (len(bloques) != 1 or len(texto) % 4):
            continue
        if not all(patron.fullmatch(bloque) for bloque in bloques):
            continue
        # El patrón por sí solo no comprueba los rangos ni la validez del UTF-8.
        try:
            decode(texto, codec)
        except DecodeError:
            continue
        formatos.append(nombre)

    return formatos or ["Texto normal"]


def detectar(texto: str) -> str:
    """Devuelve una sola etiqueta para quienes esperan el resultado original."""
    return detectar_formatos(texto)[0]
