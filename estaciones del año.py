def determinar_estacion():
    mes = int(input("Ingrese el número del mes (1-12): "))

    match mes:
        case 12 | 1 | 2:
            print("La estación es: Invierno")

        case 3 | 4 | 5:
            print("La estación es: Primavera")

        case 6 | 7 | 8:
            print("La estación es: Verano")

        case 9 | 10 | 11:
            print("La estación es: Otoño")

        case _:
            print("Mes no válido")


if __name__ == "__main__":
    determinar_estacion()