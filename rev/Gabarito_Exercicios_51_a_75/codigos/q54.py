# Solução da questão 54 - Python 3.11+

def eh_bissexto(ano: int) -> bool:
    return ano % 400 == 0 or (ano % 4 == 0 and ano % 100 != 0)


def anos_bissextos(inicio: int, fim: int) -> list[int]:
    if inicio > fim:
        raise ValueError("O ano inicial não pode superar o final.")
    return [ano for ano in range(inicio, fim + 1) if eh_bissexto(ano)]


def executar() -> None:
    try:
        inicio = int(input("Ano inicial: "))
        fim = int(input("Ano final: "))
        anos = anos_bissextos(inicio, fim)
    except ValueError as erro:
        print(f"Entrada inválida: {erro}")
        return
    print("Anos:", anos)
    print("Quantidade:", len(anos))


if __name__ == "__main__":
    executar()
