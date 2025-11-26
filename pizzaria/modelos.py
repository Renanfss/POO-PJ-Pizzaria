from dataclasses import dataclass


class SaborNaoEscolhidoError(Exception):
    '''
    Exceção personalizada para indicar que o sabor da pizza não foi escolhido.
    '''
    def __init__(self):
        super().__init__("Escolha um sabor de pizza antes de enviar o pedido.")

#Data Class para representar um pedido de pizza
@dataclass
class PedidoPizza:
    cliente: str
    sabor: str
    tamanho: str