"""Dados de exemplo: cardápio e restaurante usados ao iniciar a aplicação."""
from modelo.Cardapio import Cardapio
from modelo.Restaurante import Restaurante

ITENS = [
    ("Prato", "Couvert", 31.00, "Entrada"),
    ("Prato", "Ceviche de Peixe", 38.00, "Entrada"),
    ("Prato", "Batata Trufada", 40.00, "Entrada"),
    ("Prato", "Camarão Internacional", 129.00, "Serve 4 pessoas"),
    ("Prato", "Camarão Teryiaki", 142.00, "Serve 4 pessoas"),
    ("Prato", "Frango Mediterrâneo", 67.00, "Prato Individual"),
    ("Prato", "Peixe com Amêndoas e Risoto Siciliano", 69.00, "Prato Individual"),
    ("Bebida", "Mojito", 24.50, "Drink Alcoólico"),
    ("Bebida", "Negroni", 30.00, "Drink Alcoólico"),
    ("Bebida", "Cuarenta Y Tres", 24.50, "Dose"),
    ("Bebida", "Old Parr", 26.50, "Dose"),
    ("Bebida", "Água de Coco", 11.00, "Copo"),
    ("Bebida", "Suco de Frutas", 12.90, "Copo"),
    ("Bebida", "Água Mineral S/ Gás", 7.00, "Garrafa"),
    ("Sobremesa", "Petit Gateau de Chocolate", 33.00, "Individual"),
    ("Sobremesa", "Taça Tiramisu", 19.00, "Individual"),
    ("Sobremesa", "Sorvete Artesanal", 20.00, "Individual"),
    ("Sobremesa", "Cartola", 30.00, "Individual"),
    ("Sobremesa", "Brownie Vegano", 26.00, "Individual"),
    ("Sobremesa", "Cocada de Forno", 33.00, "Individual"),
    ("Sobremesa", "Mousse de Chocolate", 23.00, "Individual"),
]


def criar_cardapio() -> Cardapio:
    cardapio = Cardapio()
    for categoria, nome, valor, descricao in ITENS:
        cardapio.incluir_item(Cardapio.criar_item(categoria, nome, valor, descricao))
    return cardapio


def criar_restaurante(quantidade_mesas: int = 8) -> Restaurante:
    return Restaurante(criar_cardapio(), quantidade_mesas)
