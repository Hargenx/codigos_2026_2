def zerar_abaixo_inplace(nums, limite): 
    """modifica a própria lista recebida (sem return), trocando por 0 todos os elementos estritamente menores que limite."""
    for indice, valor in enumerate(nums):
        if valor < limite:
            nums[indice] = 0

def zerar_abaixo_copia(nums, limite): 
    """não altera a lista original e retorna uma nova lista com os elementos estritamente menores que limite trocados por 0."""
    return [0 if valor < limite else valor for valor in nums]

if __name__ == "__main__":
    lista = [10, 4, 8, 2, 15]
    limite = 6

    print("Lista original:", lista)
    zerar_abaixo_inplace(lista, limite)
    print("Lista após zerar_abaixo_inplace:", lista)
    nova = zerar_abaixo_copia(lista, limite)
    print("Nova lista:", nova)

    print()


    print("Lista original após zerar_abaixo_inplace:", lista)