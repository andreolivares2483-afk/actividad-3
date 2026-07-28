def informacion():
    opcion = input("Escriba artista, pelicula, serie, anime o musica: ")

    match opcion:
        case "artista":
            print("Artista: Bad Bunny")

        case "pelicula":
            print("Película: Avatar")

        case "serie":
            print("Serie: Stranger Things")

        case "anime":
            print("Anime: Naruto")

        case "musica":
            print("Música: Pop")


if __name__ == "__main__":
    informacion()