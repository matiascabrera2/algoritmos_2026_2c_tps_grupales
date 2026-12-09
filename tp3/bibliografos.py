from grafo import Grafo
from collections import deque
import math
import random
from collections import Counter

class contador:
    def __init__(self):
        self.valor = 0

    def obtenerValor(self):
        return self.valor
    def aumentar(self):
        self.valor+=1
def camino(padres, corte):
    camino = []
    while corte is not None:
        camino.append(corte)
        corte = padres[corte]
    camino.reverse()
    return camino
def bfs(grafo, origen, corte = None):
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
                return orden, camino(padres, corte)
            
    if corte is not None and corte not in padres:
        return orden, []
    return orden, camino(padres, corte)

def bfsAcotado (grafo, vertice, grado):
    lista, _ = bfs(grafo, vertice)
    resultado = []
    for v in lista:
        if lista[v] <= grado and lista[v] != 0:
            resultado.append(v)
    
    return resultado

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
    
    while cola:
        v = cola.popleft()
        for w in grafo.adyacentes(v):
            if w not in visitado:
                visitado.add(w)
                padre[w] = v
                cola.append(w)

            if w == origen:
                resultado = [origen]
                k = v
                while k is not None:
                    resultado.append(k)
                    k = padre[k]
                resultado.reverse()
                return resultado
                
def cfc(grafo):
    resultado = []
    orden = {}
    masbajo = {}
    pila = deque()
    apilados = set()
    contador = 0
    vertices = grafo.obtenervertices()

    for origen in vertices:
        if origen in orden:
            continue
        orden[origen] = masbajo[origen] = contador
        contador = contador+1
        pila.append(origen)
        apilados.add(origen)
        aux = [(origen, iter(grafo.adyacentes(origen)))]
        while aux:
            vertice, it = aux[-1]
            for w in it:
                if w not in orden:
                    orden[w] = masbajo[w] = contador
                    contador = contador+1
                    pila.append(w)
                    apilados.add(w)
                    aux.append((w, iter(grafo.adyacentes(w))))
                    break
                elif w in apilados:
                    masbajo[vertice] = min(masbajo[vertice], orden[w])
            else:
                aux.pop()
                if aux:
                    padre = aux[-1][0]
                    masbajo[padre] = min(masbajo[padre], masbajo[vertice])
                if masbajo[vertice] == orden[vertice]:
                    componente = []
                    while True:
                        w = pila.pop()
                        apilados.discard(w)
                        componente.append(w)
                        if w == vertice:
                            break
                    resultado.append(componente)
    return resultado

def grados(grafo):
    grados = {}
    for v in grafo.obtenervertices():
        grados[v] = len(grafo.adyacentes(v))
    return grados

def gradosEntrada(grafo):
    grados = {}
    for v in grafo:
        grados[v] = 0
    
    for v in grafo:
        for w in grafo.adyacentes(v):
            grados[w] += 1
    return grados


def pageRank(grafo):
    n = len(grafo.obtenervertices())
    d = 0.85
    tolerancia = 1.0e-6
    gradosalida = grados(grafo)
    vertices = list(grafo.obtenervertices())
    w = {u: 1/n for u in vertices}
    v = pageRankPaso(grafo, w, d, gradosalida)
    iteracion =0
    
    while (sum((w[u] - v[u]) ** 2 for u in vertices))>= tolerancia**2:
        w = v
        v = pageRankPaso(grafo, w, d, gradosalida)
        iteracion += 1
        if iteracion > 100:
            break
    return v

def pageRankPaso(grafo, w, d, grados):
    n = len(w)
    sobras = sum(w[v] for v in w if grados[v] == 0)/n
    nuevo = {}
    for i in w:
        siguiente = sum(w[j] / grados[j] for j in grafo.entrantes(i) if grados[j]>0)
        nuevo[i] = d*(siguiente + sobras) + (1-d)/n
    return nuevo


def labelPropagation (grafo, maxIter = 100):
    vertices = list(grafo.obtenervertices())
    label = {v: v for v in vertices}
    for _ in range (maxIter):
        random.shuffle(vertices)
        flag = False

        for v in vertices:
            ady = grafo.adyacentes(v)
            if not ady:
                continue

            contador = Counter(label[u] for u in ady)
            mejor = max(contador.values())
            elegidos= [lbl for lbl, c in contador.items() if c == mejor]
            if label[v] in elegidos:
                continue
            label[v] = random.choice(elegidos)
            flag = True
        if not flag:
            break
    comunidades = {}
    for v, lbl in label.items():
        comunidades.setdefault(lbl, set()).add(v)
    return list(comunidades.values())