from grafo import Grafo
from collections import deque


def bfs(grafo, origen, corte = None   ):
    padres = {}
    cola = deque()
    orden = {}
    visitados = {}
    visitados[origen] = True
    padres[origen] = None
    orden[origen] = 0
    cola.append(origen)
    resultado = []
    while cola:
        v = cola.popleft()
        resultado.append(v)
        for w in grafo.adyacentes(v):
            if w not in visitados:
                visitados[w] = True
                padres[w] = v
                orden[w] = orden[v]+1
                cola.append(w)
            if w == corte and w is not None:
                return padres, orden, resultado
    
    return padres, orden, resultado

def dfs(grafo, origen):
    padre = {}
    visitado =set()
    orden = {}
    padre[origen] = None
    orden[origen] =0 
    visitado.add(origen)
    recursionDFS(grafo, origen, visitado, padre, orden)
    return padre, orden



def recursionDFS(grafo, origen, visitado, padre, orden):
    for w in grafo.adyacentes(origen):
        if w not in visitado:
            visitado.add(w)
            padre[w] = origen
            orden[w] = orden[origen]+1
            recursionDFS(grafo, w, visitado, padre, orden)


def cicloMasCorto(grafo, origen):
    visitado = set()
    visitado.add(origen)
    padre = {}
    cola = deque()
    cola.append(origen)
    padre[origen] = None
    orden =  {}
    orden[origen] = 0
    
    while cola:
        v = cola.popleft()
        for w in grafo.adyacentes(v):
            if w not in visitado:
                visitado.add(w)
                padre[w] = v
                cola.append(w)
                orden[w] = orden[v]+1

            if w == origen and v != padre[w]:
                resultado = []
                resultado.append(w)
                k = v
                while k is not None:
                    resultado.append(k)
                    k = padre[k]
                resultado.reverse()
                return resultado
                
            
    

