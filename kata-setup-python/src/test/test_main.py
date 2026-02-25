import pytest

from src.main import start, creacion_robot


def test_main_start():
    with pytest.raises(NotImplementedError):
        start()

def test_estado_inicial():
    posicion_inicial = creacion_robot(0, 0, "N")
    assert posicion_inicial[0] == 0
    assert posicion_inicial[1] == 0
    assert posicion_inicial[2] == "N"