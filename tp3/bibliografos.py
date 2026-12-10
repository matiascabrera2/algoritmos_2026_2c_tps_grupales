import random
from collections import Counter, deque

_AMORTIGUACION = 0.85
_TOLERANCIA = 1.0e-6
_MAX_ITERACIONES_PR = 100
_MAX_ITERACIONES_LP = 20
_SEMILLA_LP = 0


def reconstruir_camino(padres, destino):
    camino = []
    while destino is not None:
        camino.append(destino)
        destino = padres[destino]
    camino.reverse()
    return camino


def camino_minimo_multiple(grafo, origenes, prioridad):
    padres = {o: None for o in origenes if o in grafo}
    nivel = list(padres)
    while nivel:
        alcanzados = [v for v in nivel if v in prioridad]
        if alcanzados:
            return reconstruir_camino(padres, min(alcanzados, key=prioridad.get))
        siguiente = []
        for v in nivel:
            for w in grafo.adyacentes(v):
                if w not in padres:
                    padres[w] = v
                    siguiente.append(w)
        nivel = siguiente
    return None


def camino_minimo(grafo, origen, destino):
    return camino_minimo_multiple(grafo, [origen], {destino: 0})


def alcanzables_hasta(grafo, origen, saltos):
    if origen not in grafo:
        return []
    visitados = {origen}
    nivel = [origen]
    alcanzados = []
    while nivel and saltos > 0:
        siguiente = []
        for v in nivel:
            for w in grafo.adyacentes(v):
                if w not in visitados:
                    visitados.add(w)
                    siguiente.append(w)
        alcanzados += siguiente
        nivel = siguiente
        saltos -= 1
    return alcanzados


def ciclo_minimo(grafo, origen):
    """Ciclo simple mas corto que empieza y termina en origen. None si no hay."""
    if origen not in grafo:
        return None
    padres = {origen: None}
    cola = deque([origen])
    while cola:
        v = cola.popleft()
        for w in grafo.adyacentes(v):
            if w == origen:
                return reconstruir_camino(padres, v) + [origen]
            if w not in padres:
                padres[w] = v
                cola.append(w)
    return None


def _desapilar_hasta(v, pila, en_pila):
    componente = []
    w = None
    while w != v:
        w = pila.pop()
        en_pila.discard(w)
        componente.append(w)
    return componente


def componentes_fuertemente_conexas(grafo):
    orden, bajo = {}, {}
    pila, en_pila = [], set()
    componentes = []
    for inicio in grafo:
        if inicio in orden:
            continue
        orden[inicio] = bajo[inicio] = len(orden)
        pila.append(inicio)
        en_pila.add(inicio)
        recorrido = [(inicio, iter(grafo.adyacentes(inicio)))]
        while recorrido:
            v, hijos = recorrido[-1]
            for w in hijos:
                if w not in orden:
                    orden[w] = bajo[w] = len(orden)
                    pila.append(w)
                    en_pila.add(w)
                    recorrido.append((w, iter(grafo.adyacentes(w))))
                    break
                if w in en_pila:
                    bajo[v] = min(bajo[v], orden[w])
            else:
                recorrido.pop()
                if recorrido:
                    padre = recorrido[-1][0]
                    bajo[padre] = min(bajo[padre], bajo[v])
                if bajo[v] == orden[v]:
                    componentes.append(_desapilar_hasta(v, pila, en_pila))
    return componentes


def pagerank(grafo):
    n = len(grafo)
    if n == 0:
        return {}
    ady = {v: grafo.adyacentes(v) for v in grafo}
    puntaje = {v: 1 / n for v in ady}
    for _ in range(_MAX_ITERACIONES_PR):
        sin_salida = sum(p for v, p in puntaje.items() if not ady[v])
        base = (1 - _AMORTIGUACION) / n + _AMORTIGUACION * sin_salida / n
        nuevo = dict.fromkeys(ady, base)
        for v, p in puntaje.items():
            if ady[v]:
                parte = _AMORTIGUACION * p / len(ady[v])
                for w in ady[v]:
                    nuevo[w] += parte
        cambio = sum((nuevo[v] - puntaje[v]) ** 2 for v in puntaje)
        puntaje = nuevo
        if cambio < _TOLERANCIA ** 2:
            break
    return puntaje


def _etiqueta_mas_frecuente(vecinos, etiquetas, actual, azar):
    frecuencias = Counter(etiquetas[u] for u in vecinos)
    maxima = max(frecuencias.values())
    candidatas = [e for e, f in frecuencias.items() if f == maxima]
    return actual if actual in candidatas else azar.choice(candidatas)


def label_propagation(grafo):
    entrantes = {v: [] for v in grafo}
    for v in grafo:
        for w in grafo.adyacentes(v):
            if w != v:
                entrantes[w].append(v)
    etiquetas = {v: v for v in grafo}
    vertices = grafo.obtener_vertices()
    azar = random.Random(_SEMILLA_LP)
    hubo_cambios = True
    iteraciones = 0
    while hubo_cambios and iteraciones < _MAX_ITERACIONES_LP:
        hubo_cambios = False
        azar.shuffle(vertices)
        for v in vertices:
            if entrantes[v]:
                nueva = _etiqueta_mas_frecuente(entrantes[v], etiquetas, etiquetas[v], azar)
                hubo_cambios |= nueva != etiquetas[v]
                etiquetas[v] = nueva
        iteraciones += 1
    comunidades = {}
    for v, etiqueta in etiquetas.items():
        comunidades.setdefault(etiqueta, []).append(v)
    return list(comunidades.values())
