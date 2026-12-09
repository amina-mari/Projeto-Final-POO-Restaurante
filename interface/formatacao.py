"""Funções de apresentação (formato brasileiro)."""


def moeda(valor: float) -> str:
    texto = f"{valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return f"R$ {texto}"


def minutos(valor: int) -> str:
    return f"{valor} min" if valor else "—"
