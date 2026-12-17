def bubble_sort(puntajes):
    for fin in range(len(puntajes) - 1, 0, -1):
        hubo_cambio = False
        for i in range(fin):
            if puntajes[i] < puntajes[i + 1]:
                puntajes[i], puntajes[i + 1] = puntajes[i + 1], puntajes[i]
                hubo_cambio = True
        if not hubo_cambio:
            break


if __name__ == "__main__":
    puntajes = [60, 90, 75, 80]
    bubble_sort(puntajes)
    print("Puntajes del torneo de mayor a menor:", puntajes)
