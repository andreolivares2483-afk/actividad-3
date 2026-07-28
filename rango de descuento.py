def calcular_descuento():
    precio = float(input("Ingrese el precio del producto: "))

    if precio <= 100:
        descuento = precio * 0.05
        precio_final = precio - descuento
        print("Descuento aplicado: 5%")
        print("Precio final:", precio_final)

    elif precio <= 200:
        descuento = precio * 0.10
        precio_final = precio - descuento
        print("Descuento aplicado: 10%")
        print("Precio final:", precio_final)

    elif precio <= 500:
        descuento = precio * 0.15
        precio_final = precio - descuento
        print("Descuento aplicado: 15%")
        print("Precio final:", precio_final)

    else:
        descuento = precio * 0.20
        precio_final = precio - descuento
        print("Descuento aplicado: 20%")
        print("Precio final:", precio_final)


if __name__ == "__main__":
    calcular_descuento()