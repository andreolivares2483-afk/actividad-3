def convertidor_temperatura():
    celsius = float(input("Ingrese la temperatura en Celsius: "))

    tipo = input("Convertir a (F = Fahrenheit / K = Kelvin): ").upper()

    match tipo:
        case "F":
            resultado = (celsius * 9 / 5) + 32
            print("Temperatura en Fahrenheit:", resultado)

        case "K":
            resultado = celsius + 273.15
            print("Temperatura en Kelvin:", resultado)

        case _:
            print("Conversión no válida")


if __name__ == "__main__":
    convertidor_temperatura()