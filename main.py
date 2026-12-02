
from arboles import ArbolBinario

arbol = ArbolBinario()

arbol.agregar_pedidos("HG235", 2)
arbol.agregar_pedidos("HG769", 1)
arbol.agregar_pedidos("HG245", 3)
arbol.agregar_pedidos("HG532", 1)

print(arbol.obtener_pedidos())
print(arbol.obtener_pedidos())
print(arbol.obtener_pedidos())
print(arbol.obtener_pedidos())
