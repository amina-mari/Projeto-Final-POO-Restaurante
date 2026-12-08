from modelo.RestauranteError import RestauranteError

class PedidoVazioError(RestauranteError):
    """Tentativa de fechar um pedido que não tem itens."""