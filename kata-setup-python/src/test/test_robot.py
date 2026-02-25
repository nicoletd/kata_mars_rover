import pytest
from src.robot import Robot
NORTE = "N"
SUR = "S"
ESTE = "E"
OESTE = "O"


def test_construccion_valida():
    posicion_inicial = Robot(0, 0, NORTE)
    assert posicion_inicial.x == 0
    assert posicion_inicial.y == 0
    assert posicion_inicial.punto_cardinal == NORTE

def test_construccion_invalida():
    with pytest.raises(ValueError):
        Robot("0", 0, NORTE)
    with pytest.raises(ValueError):
        Robot(0, "0", NORTE)
    with pytest.raises(ValueError):
        Robot(0, 0, "X")
    with pytest.raises(ValueError):
        Robot(0, 0, 1)

def test_moverse_hacia_delante_desde_0_0_N():
    robot = Robot(0, 0, NORTE)
    robot.moverse_hacia_delante()
    assert robot.x == 0
    assert robot.y == 1
    assert robot.punto_cardinal == NORTE

def test_moverse_hacia_delante_desde_0_0_E():
    robot = Robot(0, 0, ESTE)
    robot.moverse_hacia_delante()
    assert robot.x == 1
    assert robot.y == 0
    assert robot.punto_cardinal == ESTE

def test_moverse_hacia_delante_desde_0_0_S():
    robot = Robot(0, 0, SUR)
    robot.moverse_hacia_delante()
    assert robot.x == 0
    assert robot.y == -1
    assert robot.punto_cardinal == SUR

def test_moverse_hacia_delante_desde_0_0_O():
    robot = Robot(0, 0, OESTE)
    robot.moverse_hacia_delante()
    assert robot.x == -1
    assert robot.y == 0
    assert robot.punto_cardinal == OESTE

def test_moverse_hacia_atras_desde_0_0_N():
    robot = Robot(0, 0, NORTE)
    robot.moverse_hacia_atras()
    assert robot.x == 0
    assert robot.y == -1
    assert robot.punto_cardinal == NORTE

def test_moverse_hacia_atras_desde_0_0_E():
    robot = Robot(0, 0, ESTE)
    robot.moverse_hacia_atras()
    assert robot.x == -1
    assert robot.y == 0
    assert robot.punto_cardinal == ESTE

def test_moverse_hacia_atras_desde_0_0_S():
    robot = Robot(0, 0, SUR)
    robot.moverse_hacia_atras()
    assert robot.x == 0
    assert robot.y == 1
    assert robot.punto_cardinal == SUR

def test_moverse_hacia_atras_desde_0_0_O():
    robot = Robot(0, 0, OESTE)
    robot.moverse_hacia_atras()
    assert robot.x == 1
    assert robot.y == 0
    assert robot.punto_cardinal == OESTE

def test_girar_a_la_derecha_desde_N():
    robot = Robot(0, 0, NORTE)
    robot.girar_a_la_derecha()
    assert robot.punto_cardinal == ESTE

def test_girar_a_la_derecha_desde_E():
    robot = Robot(0, 0, ESTE)
    robot.girar_a_la_derecha()
    assert robot.punto_cardinal == SUR

def test_girar_a_la_derecha_desde_S():
    robot = Robot(0, 0, SUR)
    robot.girar_a_la_derecha()
    assert robot.punto_cardinal == OESTE

def test_girar_a_la_derecha_desde_O():
    robot = Robot(0, 0, OESTE)
    robot.girar_a_la_derecha()
    assert robot.punto_cardinal == NORTE

def test_comandos_r_f_f_r_b():
    robot = Robot(0, 0, NORTE)
    robot.ejecutar_comandos(["r", "f", "f", "r", "b"])
    assert robot.x == 2
    assert robot.y == 1
    assert robot.punto_cardinal == SUR

def test_comandos_b_l_f_R_b_B_b():
    robot = Robot(0, 0, NORTE)
    robot.ejecutar_comandos(["b", "l", "f", "R", "b", "B", "b"])
    assert robot.x == -1
    assert robot.y == -4
    assert robot.punto_cardinal == NORTE

def test_comandos_error():
    robot = Robot(0, 0, NORTE)
    with pytest.raises(ValueError):
        robot.ejecutar_comandos(["b", "l", "f", "r", "b", "b", "bb"])

def test_str():
    robot = Robot(2, 3, ESTE)
    assert str(robot) == "Robot en (2, 3) mirando hacia E"