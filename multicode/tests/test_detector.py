import pytest

from multicode import app
from multicode.core.detector import detectar


@pytest.mark.parametrize(
    "texto, esperado",
    [
        ("65 66", "Formatos posibles: ASCII, Hexadecimal"),
        ("01000001", "Formatos posibles: Binario, Hexadecimal"),
        ("10 11", "Formatos posibles: Binario, ASCII, Hexadecimal"),
        ("  72 111  ", "Formato detectado: ASCII"),
        ("4A 4b", "Formato detectado: Hexadecimal"),
        ("U+0041 U+1F600", "Formato detectado: Unicode"),
        ("SG9sYQ==", "Formato detectado: Base64"),
        ("Hola Mundo", "Formato detectado: Texto normal"),
    ],
)
def test_menu_detector(texto, esperado, monkeypatch, capsys):
    entradas = iter([texto, "salir"])
    monkeypatch.setattr("builtins.input", lambda _: next(entradas))
    app._menu_detector()
    assert esperado in capsys.readouterr().out.splitlines()


@pytest.mark.parametrize(
    "texto", ["", "   ", "dato U+0041", "U+110000", "ABC", "SG9sYQ=", "////"]
)
def test_descarta_coincidencias_invalidas(texto):
    assert detectar(texto) == "Texto normal"


def test_detectar_conserva_la_primera_coincidencia():
    assert detectar("65 66") == "ASCII"
