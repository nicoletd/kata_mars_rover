from dataclasses import dataclass
NORTE = "N"
SUR = "S"
ESTE = "E"
OESTE = "O"


@dataclass
class Robot:
    x: int
    y: int
    punto_cardinal: str

    def __post_init__(self):
        permitidos = (NORTE, SUR, ESTE, OESTE)
        if not isinstance(self.x, int) or not isinstance(self.y, int):
            raise ValueError("x e y tienen que ser enteros")
        if not isinstance(self.punto_cardinal, str) or self.punto_cardinal not in permitidos:
            raise ValueError(f"punto_cardinal tiene que ser {permitidos}")

    def moverse_hacia_delante(self):
        if self.punto_cardinal == NORTE:
            self.y += 1
        elif self.punto_cardinal == SUR:
            self.y -= 1
        elif self.punto_cardinal == ESTE:
            self.x += 1
        elif self.punto_cardinal == OESTE:
            self.x -= 1

    def moverse_hacia_atras(self):
        if self.punto_cardinal == NORTE:
            self.y -= 1
        elif self.punto_cardinal == SUR:
            self.y += 1
        elif self.punto_cardinal == ESTE:
            self.x -= 1
        elif self.punto_cardinal == OESTE:
            self.x += 1
    
    def girar_a_la_derecha(self):
        if self.punto_cardinal == NORTE:
            self.punto_cardinal = ESTE
        elif self.punto_cardinal == ESTE:
            self.punto_cardinal = SUR
        elif self.punto_cardinal == SUR:
            self.punto_cardinal = OESTE
        elif self.punto_cardinal == OESTE:
            self.punto_cardinal = NORTE
    
    def girar_a_la_izquierda(self):
        if self.punto_cardinal == NORTE:
            self.punto_cardinal = OESTE
        elif self.punto_cardinal == OESTE:
            self.punto_cardinal = SUR
        elif self.punto_cardinal == SUR:
            self.punto_cardinal = ESTE
        elif self.punto_cardinal == ESTE:
            self.punto_cardinal = NORTE

    def ejecutar_comandos(self, comandos):
        permitidos = ("f", "b", "r", "l")
        for comando in comandos:
            if not isinstance(comando, str) or comando.lower() not in permitidos:
                raise ValueError(f"Comando inválido: {comando}")
            comando = comando.lower()
            if comando == "f":
                self.moverse_hacia_delante()
            elif comando == "b":
                self.moverse_hacia_atras()
            elif comando == "r":
                self.girar_a_la_derecha()
            elif comando == "l":
                self.girar_a_la_izquierda()

    def __str__(self):
        return f"Robot en ({self.x}, {self.y}) mirando hacia {self.punto_cardinal}"