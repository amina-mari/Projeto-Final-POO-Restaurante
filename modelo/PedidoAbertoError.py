from modelo.RestauranteError import RestauranteError

class PedidoAbertoError(RestauranteError):
    """Tentativa de abrir um novo pedido enquanto já existe um pedido aberto."""