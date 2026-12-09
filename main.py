from modelo.Bebida import Bebida
from modelo.Prato import Prato
from modelo.Sobremesa import Sobremesa
from modelo.Pedido import Pedido
from modelo.Restaurante import Restaurante
from modelo.Cardapio import Cardapio

prato1 = Prato("Couvert", 31.00, "Entrada")
prato2 = Prato("Ceviche de Peixe", 38.00, "Entrada")
prato3 = Prato("Batata Trufada", 40.00, "Entrada")
prato4 = Prato("Camarão Internacional", 129.00, "Serve 4 pessoas")
prato5 = Prato("Camarão Teryiaki", 142.00, "Serve 4 pessoas")
prato6 = Prato("Frango Mediterrâneo", 67.00, "Prato Individual")
prato7 = Prato("Peixe com Amêndoas e Risoto Siciliano", 69.00, "Prato Individual")

bebida1 = Bebida("Mojito", 24.50, "Drink Alcoólico")
bebida2 = Bebida("Negroni", 30.00, "Drink Alcoólico")
bebida3 = Bebida("Cuarenta Y Tres", 24.50, "Dose")
bebida4 = Bebida("Old Parr", 26.50, "Dose")
bebida5 = Bebida("Água de Coco", 11.00, "Copo")
bebida6 = Bebida("Suco de Frutas", 12.90, "Copo")
bebida7 = Bebida("Água Mineral S/ Gás", 7.00, "Garrafa")

sobremesa1 = Sobremesa("Petit Gateau de Chocolate", 33.00, "Individual")
sobremesa2 = Sobremesa("Taça Tiramisu", 19.00, "Individual")
sobremesa3 = Sobremesa("Sorvete Artesanal", 20.00, "Individual")
sobremesa4 = Sobremesa("Cartola", 30.00, "Individual")
sobremesa5 = Sobremesa("Brownie Vegano", 26.00, "Individual")
sobremesa6 = Sobremesa("Cocada de Forno", 33.00, "Individual")
sobremesa7 = Sobremesa("Mousse de Chocolate", 23.00, "Individual")

cardapio = Cardapio()

cardapio.incluir_item(prato1)
cardapio.incluir_item(prato2)
cardapio.incluir_item(prato3)
cardapio.incluir_item(prato4)
cardapio.incluir_item(prato5)
cardapio.incluir_item(prato6)
cardapio.incluir_item(prato7)

cardapio.incluir_item(bebida1)
cardapio.incluir_item(bebida2)
cardapio.incluir_item(bebida3)
cardapio.incluir_item(bebida4)
cardapio.incluir_item(bebida5)
cardapio.incluir_item(bebida6)
cardapio.incluir_item(bebida7)

cardapio.incluir_item(sobremesa1)
cardapio.incluir_item(sobremesa2)
cardapio.incluir_item(sobremesa3)
cardapio.incluir_item(sobremesa4)
cardapio.incluir_item(sobremesa5)
cardapio.incluir_item(sobremesa6)
cardapio.incluir_item(sobremesa7)

print(cardapio.listar_itens())

sobremesa8 = Sobremesa("Mousse de Limão", 23.00, "Individual")

cardapio.incluir_item(sobremesa8)

print(cardapio.listar_itens())

cardapio.editar_item(sobremesa8, "Mousse de Limão Siciliano")

print(cardapio.listar_itens())

cardapio.excluir_item(sobremesa8)

print(cardapio.listar_itens())

restaurante = Restaurante(cardapio, 7)

restaurante.abrir_pedido(6, [(prato5, 1), (prato3, 2), (bebida5, 1)])
restaurante.abrir_pedido(6, [(prato5, 1), (prato3, 2), (bebida5, 1)])

print(restaurante.mesas[6].pedido)

restaurante.mesas[6].pedido.fechar_pedido()

try:
    restaurante.abrir_pedido(6, [(prato5, 1), (prato3, 2), (bebida5, 1)])
except Exception as erro:
    print(erro)

print(restaurante.mesas[6].conta_final())

restaurante.abrir_pedido(3, [(prato5, 1), (prato3, 2), (bebida5, 1)])

print(restaurante.faturamento)