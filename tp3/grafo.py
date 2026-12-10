import random


class Grafo:
    """Grafo pesado, implementado con diccionarios de adyacencia."""

    def __init__(self, es_dirigido=False, vertices_init=()):
        self.es_dirigido = es_dirigido
        self.adyacencias = {}
        for v in vertices_init:
            self.agregar_vertice(v)

    def __contains__(self, v):
        return v in self.adyacencias

    def __len__(self):
        return len(self.adyacencias)

    def __iter__(self):
        return iter(self.adyacencias)

    def __str__(self):
        return "\n".join(f"{v}: {list(ady)}" for v, ady in self.adyacencias.items())

    def agregar_vertice(self, v):
        if v not in self.adyacencias:
            self.adyacencias[v] = {}

    def borrar_vertice(self, v):
        self._validar(v)
        del self.adyacencias[v]
        for ady in self.adyacencias.values():
            ady.pop(v, None)

    def agregar_arista(self, v, w, peso=1):
        self._validar(v, w)
        self.adyacencias[v][w] = peso
        if not self.es_dirigido:
            self.adyacencias[w][v] = peso

    def borrar_arista(self, v, w):
        if not self.estan_unidos(v, w):
            raise ValueError("La arista no existe")
        del self.adyacencias[v][w]
        if not self.es_dirigido:
            del self.adyacencias[w][v]

    def estan_unidos(self, v, w):
        return v in self.adyacencias and w in self.adyacencias[v]

    def peso_arista(self, v, w):
        if not self.estan_unidos(v, w):
            raise ValueError("La arista no existe")
        return self.adyacencias[v][w]

    def obtener_vertices(self):
        return list(self.adyacencias)

    def vertice_aleatorio(self):
        return random.choice(self.obtener_vertices())

    def adyacentes(self, v):
        self._validar(v)
        return list(self.adyacencias[v])

    def _validar(self, *vertices):
        for v in vertices:
            if v not in self.adyacencias:
                raise ValueError(f"El vertice {v} no pertenece al grafo")
