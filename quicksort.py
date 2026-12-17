def quicksort(precios):
    if len(precios) < 2:
        return precios

    pivote = precios[len(precios) // 2]
    menores = [p for p in precios if p < pivote]
    iguales = [p for p in precios if p == pivote]
    mayores = [p for p in precios if p > pivote]
    return quicksort(menores) + iguales + quicksort(mayores)


if __name__ == "__main__":
    precios = [45, 18, 30, 12, 30]
    print("Precios en soles de menor a mayor:", quicksort(precios))
