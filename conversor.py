class ConversorLongitud:
    """Clase para convertir unidades de longitud"""

    def __init__(self, valor_metros: float):
        # Guardamos el valor en metros como referencia principal
        self.valor_metros = valor_metros  

    def a_kilometros(self) -> float:
        """Convierte metros a kilómetros"""
        return self.valor_metros / 1000

    def a_centimetros(self) -> float:
        """Convierte metros a centímetros"""
        return self.valor_metros * 100

    def a_milimetros(self) -> float:
        """Convierte metros a milímetros"""
        return self.valor_metros * 1000

    def __str__(self) -> str:
        """Representación en texto del objeto"""
        return f"Valor base: {self.valor_metros} metros"
