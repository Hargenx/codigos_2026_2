# Solução da questão 53 - Python 3.11+

def triangulo_valido(a: float, b: float, c: float) -> bool:
    """Testa positividade e desigualdades triangulares."""
    return (min(a, b, c) > 0 and a + b > c
            and a + c > b and b + c > a)


def classificar_triangulo(a: float, b: float, c: float) -> str:
    if not triangulo_valido(a, b, c):
        return "inválido"
    if a == b == c:
        return "equilátero"
    if a == b or a == c or b == c:
        return "isósceles"
    return "escaleno"


if __name__ == "__main__":
    for lados in [(3, 3, 3), (3, 3, 5), (3, 4, 5), (1, 2, 3)]:
        print(lados, "->", classificar_triangulo(*lados))
