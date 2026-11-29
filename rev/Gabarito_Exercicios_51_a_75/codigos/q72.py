# Solução da questão 72 - Python 3.11+

def potencia(base: int | float, expoente: int) -> int | float:
    if not isinstance(expoente, int) or expoente < 0:
        raise ValueError("O expoente deve ser inteiro não negativo.")
    if expoente == 0:  # Caso base.
        return 1
    return base * potencia(base, expoente - 1)  # Reduz o expoente.


if __name__ == "__main__":
    for par in [(2, 5), (7, 0), (-2, 3)]:
        print(par, "->", potencia(*par))
