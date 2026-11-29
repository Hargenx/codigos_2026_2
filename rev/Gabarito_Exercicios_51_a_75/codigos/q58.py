# Solução da questão 58 - Python 3.11+

from dataclasses import dataclass


@dataclass
class CaixaEletronico:
    saldo: float = 100.0

    def depositar(self, valor: float) -> None:
        if valor <= 0:
            raise ValueError("O depósito deve ser positivo.")
        self.saldo += valor

    def sacar(self, valor: float) -> None:
        if valor <= 0:
            raise ValueError("O saque deve ser positivo.")
        if valor > self.saldo:
            raise ValueError("Saldo insuficiente.")
        self.saldo -= valor


def executar() -> None:
    caixa = CaixaEletronico()
    while True:
        print("\n1 - Depositar | 2 - Sacar | 3 - Saldo | 0 - Sair")
        opcao = input("Opção: ").strip()
        if opcao == "0":
            break
        if opcao == "3":
            print(f"Saldo: R$ {caixa.saldo:.2f}")
        elif opcao in ("1", "2"):
            try:
                valor = float(input("Valor: "))
                if opcao == "1":
                    caixa.depositar(valor)
                else:
                    caixa.sacar(valor)
            except ValueError as erro:
                print(f"Operação negada: {erro}")
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    executar()
