# Solução da questão 63 - Python 3.11+

def codigo_valido(codigo: str) -> bool:
    return (len(codigo) == 8
            and all("A" <= letra <= "Z" for letra in codigo[:3])
            and codigo[3] == "-"
            and all("0" <= digito <= "9" for digito in codigo[4:]))


if __name__ == "__main__":
    codigos = ["ABC-1234", "AbC-1234", "ABC1234", "ABC-12A4"]
    for codigo in codigos:
        print(codigo, "->", codigo_valido(codigo))
