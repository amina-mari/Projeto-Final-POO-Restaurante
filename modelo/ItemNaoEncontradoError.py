from modelo.RestauranteError import RestauranteError

class ItemNaoEncontradoError(RestauranteError):
    """O item informado não existe no cardápio ou no pedido."""