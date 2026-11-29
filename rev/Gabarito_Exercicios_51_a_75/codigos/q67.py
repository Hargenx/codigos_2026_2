# Solução da questão 67 - Python 3.11+

from dataclasses import dataclass, field


@dataclass
class Recepcao:
    espera: list[str] = field(default_factory=list)

    def adicionar(self, nome: str) -> None:
        nome = nome.strip()
        if not nome:
            raise ValueError("Informe um nome não vazio.")
        self.espera.append(nome)

    def urgente(self, nome: str) -> None:
        nome = nome.strip()
        if not nome:
            raise ValueError("Informe um nome não vazio.")
        self.espera.insert(0, nome)

    def atender(self) -> str:
        if not self.espera:
            raise IndexError("Não há pessoas aguardando.")
        return self.espera.pop(0)

    def consultar(self) -> list[str]:
        return self.espera.copy()


def executar() -> None:
    recepcao = Recepcao()
    while True:
        print("\n1 - Adicionar | 2 - Urgente | 3 - Atender")
        print("4 - Consultar | 0 - Sair")
        opcao = input("Opção: ").strip()
        if opcao == "0":
            break
        try:
            if opcao == "1":
                recepcao.adicionar(input("Nome: "))
            elif opcao == "2":
                recepcao.urgente(input("Nome: "))
            elif opcao == "3":
                print("Atendido:", recepcao.atender())
            elif opcao == "4":
                print("Espera:", recepcao.consultar())
            else:
                print("Opção inválida.")
        except (ValueError, IndexError) as erro:
            print(erro)


if __name__ == "__main__":
    executar()
