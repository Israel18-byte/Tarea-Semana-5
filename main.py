from conversor import ConversorLongitud

def main():
    print("=== Conversor de Longitud ===")

    # Ejemplo: valor en metros
    valor = 123.45  # float
    conversor = ConversorLongitud(valor)

    print(f"\n{conversor}")  # uso de __str__
    print(f"En kilómetros: {conversor.a_kilometros():.3f} km")
    print(f"En centímetros: {conversor.a_centimetros():.2f} cm")
    print(f"En milímetros: {conversor.a_milimetros():.2f} mm")

    # Ejemplo de boolean: verificar si el valor en km es mayor a 1
    es_mayor_un_km = conversor.a_kilometros() > 1
    print(f"\n¿El valor supera 1 km?: {es_mayor_un_km}")


if __name__ == "__main__":
    main()
