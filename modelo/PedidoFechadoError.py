from modelo.RestauranteError import RestauranteError

class PedidoFechadoError(RestauranteError):
    """Tentativa de alterar um pedido que já foi fechado."""