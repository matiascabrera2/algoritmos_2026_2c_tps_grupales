#!/usr/bin/python3
import sys
from grafo import Grafo
import bibliografos

_MSJ_SIN_SEGUIMIENTO = "Seguimiento imposible"
_MSJ_SIN_RECORRIDO = "No se encontro recorrido"
_PARAMETROS = {"min_seguimientos": 2, "mas_imp": 1, "persecucion": 2, "comunidades": 1,
               "divulgar": 2, "divulgar_ciclo": 1, "cfc": 0}


def cargar_grafo(ruta):
    grafo = Grafo(es_dirigido=True)
    with open(ruta, encoding="utf-8") as archivo:
        for n, linea in enumerate(archivo, start=1):
            campos = linea.rstrip("\r\n").split("\t")
            if len(campos) != 2:
                print(f"Linea {n} ignorada: formato incorrecto", file=sys.stderr)
            else:
                origen, destino = campos
                grafo.agregar_vertice(origen)
                grafo.agregar_vertice(destino)
                grafo.agregar_arista(origen, destino)
    return grafo


def imprimir_camino(camino):
    print(" -> ".join(camino))


def imprimir_lista(lista):
    print(", ".join(lista))


def natural(texto):
    numero = int(texto)
    if numero < 0:
        raise ValueError("se esperaba un numero natural")
    return numero


def importantes(grafo, cache, cant):
    if not cache:
        puntajes = bibliografos.pagerank(grafo)
        cache.extend(sorted(puntajes, key=puntajes.get, reverse=True))
    return cache[:cant]


def min_seguimientos(grafo, origen, destino):
    camino = bibliografos.camino_minimo(grafo, origen, destino)
    if camino is None:
        print(_MSJ_SIN_SEGUIMIENTO)
    else:
        imprimir_camino(camino)


def mas_imp(grafo, cache, cant):
    imprimir_lista(importantes(grafo, cache, cant))


def persecucion(grafo, cache, detectives, k):
    prioridad = {v: pos for pos, v in enumerate(importantes(grafo, cache, k))}
    camino = bibliografos.camino_minimo_multiple(grafo, detectives, prioridad)
    if camino is None:
        print(_MSJ_SIN_SEGUIMIENTO)
    else:
        imprimir_camino(camino)


def comunidades(grafo, n):
    grandes = [c for c in bibliografos.label_propagation(grafo) if len(c) >= n]
    for i, comunidad in enumerate(grandes, start=1):
        print(f"Comunidad {i}: {', '.join(comunidad)}")


def divulgar(grafo, origen, saltos):
    imprimir_lista(bibliografos.alcanzables_hasta(grafo, origen, saltos))


def divulgar_ciclo(grafo, origen):
    ciclo = bibliografos.ciclo_minimo(grafo, origen)
    if ciclo is None:
        print(_MSJ_SIN_RECORRIDO)
    else:
        imprimir_camino(ciclo)


def cfc(grafo):
    for i, componente in enumerate(bibliografos.componentes_fuertemente_conexas(grafo), start=1):
        print(f"CFC {i}: {', '.join(componente)}")


def ejecutar(grafo, cache, comando, params):
    if comando == "min_seguimientos":
        min_seguimientos(grafo, params[0], params[1])
    elif comando == "mas_imp":
        mas_imp(grafo, cache, natural(params[0]))
    elif comando == "persecucion":
        persecucion(grafo, cache, params[0].split(","), natural(params[1]))
    elif comando == "comunidades":
        comunidades(grafo, natural(params[0]))
    elif comando == "divulgar":
        divulgar(grafo, params[0], natural(params[1]))
    elif comando == "divulgar_ciclo":
        divulgar_ciclo(grafo, params[0])
    elif comando == "cfc":
        cfc(grafo)


def main():
    if len(sys.argv) != 2:
        sys.exit("Uso: ./algopoli <archivo.tsv>")
    try:
        grafo = cargar_grafo(sys.argv[1])
    except OSError:
        sys.exit(f"No se pudo abrir el archivo {sys.argv[1]}")
    cache_importantes = []
    for linea in sys.stdin:
        partes = linea.split()
        if not partes:
            continue
        comando, params = partes[0], partes[1:]
        if _PARAMETROS.get(comando) != len(params):
            print(f"Comando invalido: {linea.strip()}", file=sys.stderr)
            continue
        try:
            ejecutar(grafo, cache_importantes, comando, params)
        except ValueError:
            print(f"Parametros invalidos: {linea.strip()}", file=sys.stderr)


if __name__ == "__main__":
    main()
