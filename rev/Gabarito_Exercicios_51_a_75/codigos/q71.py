# Solução da questão 71 - Python 3.11+

def copiar_registros(dados: list[list]) -> list[list]:
    """Copia a lista externa e cada sublista, sem compartilhar registros."""
    return [registro.copy() for registro in dados]


def demonstrar() -> None:
    dados = [["Ana", 7.0], ["Beto", 8.0]]
    copia = dados[:]  # Apenas a lista externa é nova.
    copia[0][1] = 10.0
    print("Após cópia rasa - dados:", dados)
    print("Após cópia rasa - copia:", copia)
    independente = copiar_registros(dados)
    independente[0][1] = 6.0
    print("Dados preservados:", dados)
    print("Cópia independente:", independente)


if __name__ == "__main__":
    demonstrar()
