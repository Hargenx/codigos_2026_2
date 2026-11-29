# Solução da questão 55 - Python 3.11+

def conferir_pagamento(cobrado: float, pago: float) -> tuple[str, float]:
    """Retorna (situação, diferença absoluta)."""
    diferenca = pago - cobrado
    if abs(diferenca) < 0.01:
        return "Quitado", abs(diferenca)
    if diferenca < 0:
        return "Valor a receber", abs(diferenca)
    return "Valor pago a mais", diferenca


def executar() -> None:
    cobrado = float(input("Valor cobrado: "))
    pago = float(input("Valor pago: "))
    situacao, diferenca = conferir_pagamento(cobrado, pago)
    print(situacao)
    if situacao != "Quitado":
        print(f"Diferença: R$ {diferenca:.2f}")


if __name__ == "__main__":
    executar()
