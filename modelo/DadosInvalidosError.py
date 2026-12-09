from modelo.RestauranteError import RestauranteError


class DadosInvalidosError(RestauranteError):
    """Dado informado é inválido (nome vazio, valor <= 0, mesa inexistente, item duplicado...)."""
