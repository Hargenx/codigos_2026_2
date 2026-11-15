def shadow_copy(lista1: list) -> None:
    lista2 = lista1
    lista2[1] = "Z"
    return lista2

def deep_copy(lista1: list) -> None:
    lista2 = lista1.copy()
    lista2[1] = "Z"
    return lista2

if __name__ == "__main__":
    lista1 = ["A", "B", "C"]
    lista = shadow_copy(lista1)
    print(lista)
    print(lista1)