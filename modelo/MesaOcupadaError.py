from modelo.RestauranteError import RestauranteError

class MesaOcupadaError(RestauranteError):
    """A mesa já tem um pedido aberto e não pode abrir outro."""