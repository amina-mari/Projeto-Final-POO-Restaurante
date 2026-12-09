from decimal import Decimal, ROUND_HALF_UP


def arredondar(valor: float) -> float:
    """Arredonda para centavos (meio para cima), evitando erros de ponto flutuante."""
    return float(Decimal(str(valor)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))
