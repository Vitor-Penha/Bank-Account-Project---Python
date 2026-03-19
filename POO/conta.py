class Conta:
    def __init__(self, saldo, numero, agencia, cliente, historico):
        self._saldo = saldo
        self._numero = numero
        self._agencia = agencia
        self._cliente = cliente
        self._historico = historico

    def saldo(self):
        pass

    def nova_conta(self, cliente, numero) -> Conta:
        pass

    def sacar(self, valor) -> bool:
        pass

    def depositar(self, valor) -> bool:
        pass

