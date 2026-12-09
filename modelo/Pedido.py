from modelo.ItemPedido import ItemPedido
from modelo.PedidoVazioError import PedidoVazioError
from modelo.PedidoFechadoError import PedidoFechadoError

class Pedido(): 
    def __init__(self, itens: list[list[ItemPedido, int]] = []):
        self.itens_pedido = itens
        self.itens_pedido = self.agrupar_itens(itens)
        self.aberto = True
    
    @property
    def valor(self):
        valor_total = 0
        for item in self.itens_pedido:
            valor_total += item[0].valor * item[1]
        
        return valor_total
    
    def adicionar_itens(self, lista_itens: list[list[ItemPedido, int]]):
        for item in lista_itens:
            if(item[1] < 1):
                raise PedidoVazioError("Não se pode adicionar uma quantidade igual ou menor que 1 a um item. Item: {item[0]}")
        
        if(self.aberto == False):
            raise PedidoFechadoError("Esse pedido se encontra fechado. Por isso o item {item[0]} não foi adicionado.")

        self.itens_pedido = self.agrupar_itens(lista_itens)

    def remover_item(self, item_a_remover: ItemPedido, quantidade): 
        for indice, item in enumerate(self.itens_pedido):
            if(item[0] == item_a_remover):
                if(quantidade == item[1]):
                    self.itens_pedido.pop(indice)
                    break
                if(quantidade < item[1] and quantidade > 0):
                    nova_tupla = [item[0], item[1] - quantidade]
                    item = nova_tupla

    def fechar_pedido(self): 
        if(len(self.itens_pedido) == 0):
            raise PedidoVazioError("O pedido não pode ser fechado por estar vazio. {self}")
        if(self.aberto == False):
            raise PedidoFechadoError("O pedido já se encontra fechado. {self}")
        
        self.aberto = False

    @property
    def tempo_estimado_pedido(self): 
        maior_tempo = 0
        for indice, item in enumerate(self.itens_pedido):
            if(indice == 0):
                maior_tempo = item[0].tempo_preparo_minutos()
            else:
                if(item[0].tempo_preparo_minutos() > maior_tempo):
                    maior_tempo = item[0].tempo_preparo_minutos()
        
        return maior_tempo

    def agrupar_itens(self, novos_itens): 
        copia_itens = self.itens_pedido[:]

        for index, item in enumerate(copia_itens):
            for item_novo in novos_itens:
                if(item[0] == item_novo[0]):
                    print(item[0], item[1])
                    print(item_novo[0], item_novo[1])
                    copia_itens[index] = [item[0], item[1] + item_novo[1]]
                    # print(item)
        return copia_itens
    
    def __str__(self):
        lista_itens_str = "Itens do Pedido: \n"
        for item in self.itens_pedido:
            lista_itens_str += str(item[0]) + " - Quantidade: " + str(item[1]) +"\n"
        return lista_itens_str