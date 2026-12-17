def buscar_paquete(paquetes, codigo):
    for i, paquete in enumerate(paquetes):
        if paquete == codigo:
            return i
    return -1


if __name__ == "__main__":
    paquetes = ["P14", "P08", "P31", "P02"]
    codigo = "P31"
    indice = buscar_paquete(paquetes, codigo)
    if indice == -1:
        print("Paquete no encontrado")
    else:
        print(f"El paquete {codigo} está en el estante {indice + 1}")
