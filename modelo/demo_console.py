"""Demonstração em console do modelo (antigo main.py), sem interface gráfica."""
from dados.carga_inicial import criar_restaurante
from modelo.DescontoCombo import DescontoCombo
from modelo.RestauranteError import RestauranteError

restaurante = criar_restaurante(7)
cardapio = restaurante.cardapio
print(cardapio.listar_itens())

camarao = cardapio.itens_cardapio[4]
batata = cardapio.itens_cardapio[2]
agua = next(i for i in cardapio.itens_cardapio if i.nome == "Água de Coco")

restaurante.abrir_pedido(6)
restaurante.adicionar_item(6, camarao, 1)
restaurante.adicionar_item(6, batata, 2)
restaurante.adicionar_item(6, agua, 1)
print(restaurante.mesa(6).pedido)
print("Tempo estimado:", restaurante.mesa(6).pedido.tempo_estimado_pedido, "min")

try:
    restaurante.abrir_pedido(6)               # mesa ocupada
except RestauranteError as erro:
    print("Erro esperado:", erro)

conta = restaurante.fechar_conta(6)
print(f"Subtotal {conta.subtotal:.2f} | desconto {conta.desconto:.2f} | taxa {conta.taxa_servico:.2f} | total {conta.total:.2f}")
print("Faturamento por categoria:", restaurante.faturamento_por_categoria())
