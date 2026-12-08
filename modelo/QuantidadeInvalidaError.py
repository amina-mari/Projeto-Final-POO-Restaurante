from modelo.RestauranteError import RestauranteError

class QuantidadeInvalidaError(RestauranteError):
    """A quantidade de um item deve ser no mínimo 1."""