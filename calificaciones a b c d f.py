def evaluar_calificacion():
    try:
        calificacion = float(input("Ingrese la calificación (0-100): "))

        if calificacion >= 90 and calificacion <= 100:
            print("Calificación: A")
        elif calificacion >= 80:
            print("Calificación: B")
        elif calificacion >= 70:
            print("Calificación: C")
        elif calificacion >= 60:
            print("Calificación: D")
        elif calificacion >= 0:
            print("Calificación: F")
        else:
            print("La calificación no puede ser negativa.")

    except ValueError:
        print("Error: Debe ingresar un número válido.")


if __name__ == "__main__":
    evaluar_calificacion()