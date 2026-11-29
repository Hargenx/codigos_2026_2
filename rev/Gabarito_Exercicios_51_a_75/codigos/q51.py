# Solução da questão 51 - Python 3.11+

def calcular_compra(quantidade: int, preco: float) -> tuple[float, float, float]:
    """Retorna (subtotal, desconto, total) da compra."""
    if quantidade <= 0 or preco <= 0:
        raise ValueError("Quantidade e preço devem ser positivos.")
    if quantidade >= 10:
        taxa = 0.10
    elif quantidade >= 5:
        taxa = 0.05
    else:
        taxa = 0.0
    subtotal = quantidade * preco
    desconto = subtotal * taxa
    return subtotal, desconto, subtotal - desconto


def executar() -> None:
    try:
        quantidade = int(input("Quantidade: "))
        preco = float(input("Preço unitário: "))
        subtotal, desconto, total = calcular_compra(quantidade, preco)
    except ValueError as erro:
        print(f"Entrada inválida: {erro}")
        return
    print(f"Subtotal: R$ {subtotal:.2f}")
    print(f"Desconto: R$ {desconto:.2f}")
    print(f"Total: R$ {total:.2f}")


if __name__ == "__main__":
    executar()
