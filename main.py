
from colas import Queue

cola_pedidos = Queue()

cola_pedidos.en_colar("HG235")
cola_pedidos.en_colar("HG769")
cola_pedidos.en_colar("HG245")

pedido = cola_pedidos.desencolar()

print("Pedido extraido:", pedido)
