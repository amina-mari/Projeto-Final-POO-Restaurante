from modelo.RestauranteError import RestauranteError

class DescontoInvalidoError(RestauranteError):
    """Percentual de desconto fora do intervalo permitido (0 a 100)."""