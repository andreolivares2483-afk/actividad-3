def conversor_monedas():
    pesos = float(input("Ingrese pesos mexicanos: "))

    moneda = input("Ingrese la moneda (USD, EUR, THB, JPY, KRW, AUD, PEN, CAD, VES, ARS): ").upper()

    match moneda:
        case "USD":
            resultado = pesos * 0.055
            print("Dólares estadounidenses:", resultado)

        case "EUR":
            resultado = pesos * 0.050
            print("Euros:", resultado)

        case "THB":
            resultado = pesos * 1.90
            print("Baht tailandés:", resultado)

        case "JPY":
            resultado = pesos * 8.10
            print("Yen japonés:", resultado)

        case "KRW":
            resultado = pesos * 75
            print("Won surcoreano:", resultado)

        case "AUD":
            resultado = pesos * 0.085
            print("Dólar australiano:", resultado)

        case "PEN":
            resultado = pesos * 0.20
            print("Sol peruano:", resultado)

        case "CAD":
            resultado = pesos * 0.075
            print("Dólar canadiense:", resultado)

        case "VES":
            resultado = pesos * 2
            print("Bolívar venezolano:", resultado)

        case "ARS":
            resultado = pesos * 50
            print("Peso argentino:", resultado)

        case _:
            print("Moneda no válida")


if __name__ == "__main__":
    conversor_monedas()